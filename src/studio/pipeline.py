"""
Stage runner: ordered, resumable, fingerprint-driven.

Each stage declares
  * `inputs(project)`  → the data it depends on (hashed into a fingerprint)
  * `run(project, ctx)` → does the work, mutates the project, returns info
  * `gate(project)`    → None if allowed, else a human-readable reason (blocked)

A stage re-runs only when its fingerprint changed (or when forced), so editing
one scene's narration re-runs narration for that scene's lines (the audio cache
handles line-level reuse) and the stages after it — nothing before it.
State is saved after every stage, so a crash never loses earlier work.
"""

from __future__ import annotations

import time
import traceback
from dataclasses import dataclass, field
from typing import Callable, Optional

from src.studio.project import Project, StageState, fingerprint, now_iso


@dataclass
class Stage:
    name: str
    run: Callable[[Project, "Context"], dict]
    inputs: Callable[[Project], object]
    gate: Callable[[Project], Optional[str]] = lambda p: None
    description: str = ""


@dataclass
class Context:
    llm: object = None                      # src.llm.LLM, resolved lazily
    force: set[str] = field(default_factory=set)
    only_scenes: Optional[set[str]] = None  # restrict per-scene work
    log: Callable[[str], None] = print

    def get_llm(self, project: Project):
        if self.llm is None:
            from src.studio.llm_select import select_llm
            self.llm = select_llm(project.llm)
        return self.llm


STAGES: list[Stage] = []


def stage(name: str, *, inputs: Callable[[Project], object], gate=None, description: str = ""):
    def deco(fn):
        STAGES.append(Stage(name, fn, inputs, gate or (lambda p: None), description))
        return fn
    return deco


def stage_names() -> list[str]:
    _load()
    return [s.name for s in STAGES]


def _load() -> None:
    """Import stage modules (they self-register, in pipeline order)."""
    if STAGES:
        return
    from src.studio import stages  # noqa: F401


def run(project: Project, *, until: Optional[str] = None, only: Optional[list[str]] = None,
        ctx: Optional[Context] = None) -> dict[str, StageState]:
    """Run stages in order up to and including `until` (or all). `only`
    restricts to the named stages (their gates still apply). Stops at the
    first blocked or failed stage."""
    _load()
    ctx = ctx or Context()
    names = [s.name for s in STAGES]
    if until and until not in names:
        raise ValueError(f"unknown stage {until!r}; stages: {names}")
    for st in STAGES:
        if only and st.name not in only:
            if until and st.name == until:
                break
            continue
        state = project.stages.setdefault(st.name, StageState())
        reason = st.gate(project)
        if reason:
            state.status, state.error, state.updated = "blocked", reason, now_iso()
            project.save()
            ctx.log(f"■ {st.name:<10} blocked — {reason}")
            break
        fp = fingerprint(st.inputs(project))
        if state.status == "done" and state.fingerprint == fp and st.name not in ctx.force:
            ctx.log(f"· {st.name:<10} up to date")
        else:
            state.status, state.error, state.updated = "running", None, now_iso()
            project.save()
            t0 = time.time()
            ctx.log(f"▶ {st.name:<10} {st.description}")
            try:
                info = st.run(project, ctx) or {}
                state = project.stages.setdefault(st.name, StageState())
                # inputs may legitimately change during the run (e.g. scene durations)
                state.fingerprint = fingerprint(st.inputs(project))
                state.status, state.info = "done", {**info, "seconds": round(time.time() - t0, 1)}
                state.updated = now_iso()
                project.save()
                ctx.log(f"✓ {st.name:<10} {_short(info)}")
            except Exception as e:
                state.status, state.error, state.updated = "failed", f"{type(e).__name__}: {e}", now_iso()
                state.info = {"traceback": traceback.format_exc()[-2000:]}
                project.save()
                ctx.log(f"✗ {st.name:<10} {state.error}")
                break
        if until and st.name == until:
            break
    return project.stages


def invalidate(project: Project, stage_name: str) -> None:
    """Mark a stage (and so everything after it) to re-run next time."""
    _load()
    names = [s.name for s in STAGES]
    for n in names[names.index(stage_name):]:
        if n in project.stages:
            project.stages[n].fingerprint = None
    project.save()


def _short(info: dict) -> str:
    keep = {k: v for k, v in info.items() if not isinstance(v, (list, dict)) and k != "seconds"}
    return ", ".join(f"{k}={v}" for k, v in list(keep.items())[:6])
