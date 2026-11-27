"""
CS Vault Studio — command line.

  python -m src.studio new "a radio telescope hears a countdown" --genre sci_fi --minutes 4
  python -m src.studio choose <slug> 1              # pick a concept → writes the script
  python -m src.studio script <slug>                # show script + rule check (also SCRIPT.md)
  python -m src.studio script-import <slug> SCRIPT.md   # load your edits back
  python -m src.studio approve-script <slug>        # gate: nothing visual happens before this
  python -m src.studio produce <slug>               # scenes → prompts → images → … → render → package
  python -m src.studio import-images <slug> <folder>    # bring in images made with any tool
  python -m src.studio regen <slug> <stage> [--scene s03]   # redo one stage (or one scene's narration)
  python -m src.studio status <slug>
  python -m src.studio approve-publish <slug>       # final human review (no upload in Phase 1)
  python -m src.studio list

Story model: --llm auto | gemini | ollama | fixture:<file.json>  (see llm_select.py for costs)
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from src.studio import actions, pipeline
from src.studio.project import Project, Section, list_projects


def _p(slug: str) -> Project:
    return Project.load(slug)


def _show_concepts(p: Project) -> None:
    for i, c in enumerate(p.concepts, 1):
        mark = "→" if c.id == p.chosen_concept else " "
        print(f" {mark} {i}. {c.title}\n      {c.logline}\n      hook: {c.hook}\n")


def _export_script(p: Project) -> Path:
    out = p.path("SCRIPT.md")
    body = [f"# {p.script.title}", "", f"_{p.script.disclaimer}_", ""]
    for s in p.script.sections:
        body += [f"## {s.heading or '—'}", "", s.text, ""]
    out.write_text("\n".join(body), encoding="utf-8")
    return out


def _show_status(p: Project) -> None:
    print(f"{p.slug}  ·  {p.genre}  ·  target {p.target_minutes} min  ·  llm={p.llm}")
    for name in pipeline.stage_names():
        st = p.stages.get(name)
        if not st:
            print(f"   {name:<10} pending")
            continue
        extra = st.error or ", ".join(f"{k}={v}" for k, v in st.info.items()
                                      if not isinstance(v, (list, dict)) and k != "traceback")
        print(f"   {name:<10} {st.status:<8} {extra[:110]}")
    if p.script:
        print(f"   script: {p.script.words} words · approved={p.script.approved}")
    ph = [s.id for s in p.scenes if s.image.source == "placeholder"]
    if ph:
        print(f"   images missing for: {' '.join(ph)}  (see images/PROMPTS.md)")
    final = p.dir / "render" / "final.mp4"
    if final.exists():
        print(f"   video: {final}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m src.studio", description="CS Vault Studio")
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new")
    n.add_argument("idea")
    n.add_argument("--genre", default="mystery",
                   choices=["mystery", "suspense", "sci_fi", "psychological_thriller", "event_inspired"])
    n.add_argument("--minutes", type=float, default=4.0)
    n.add_argument("--llm", default="auto")
    n.add_argument("--slug")
    for name in ("choose",):
        c = sub.add_parser(name)
        c.add_argument("slug")
        c.add_argument("number", type=int)
    for name in ("concepts", "script", "status", "approve-publish", "unapprove-script"):
        sub.add_parser(name).add_argument("slug")
    a = sub.add_parser("approve-script")
    a.add_argument("slug")
    a.add_argument("--force", action="store_true", help="approve despite rule errors (human override)")
    si = sub.add_parser("script-import")
    si.add_argument("slug")
    si.add_argument("file")
    pr = sub.add_parser("produce")
    pr.add_argument("slug")
    pr.add_argument("--until", default="package")
    im = sub.add_parser("import-images")
    im.add_argument("slug")
    im.add_argument("folder")
    rg = sub.add_parser("regen")
    rg.add_argument("slug")
    rg.add_argument("stage")
    rg.add_argument("--scene", action="append", help="limit to these scene ids (narration)")
    sm = sub.add_parser("sample", help="render only the opening scenes as a separate preview project")
    sm.add_argument("slug")
    sm.add_argument("--scenes", type=int, default=3)
    sm.add_argument("--images", help="folder with images for these scenes (s01.png …)")
    sub.add_parser("list")
    args = ap.parse_args(argv)
    log = print

    if args.cmd == "list":
        for x in list_projects():
            print(f"{x['slug']:<40} {x.get('genre', ''):<12} {x['title'][:50]}")
        return 0

    if args.cmd == "new":
        p = Project.create(args.idea, genre=args.genre, minutes=args.minutes, slug=args.slug, llm=args.llm)
        print(f"Project: {p.slug}  ({p.dir})")
        pipeline.run(p, until="concept")
        if p.concepts:
            _show_concepts(p)
            print(f"Next: python -m src.studio choose {p.slug} <1-{len(p.concepts)}>")
        return 0 if p.stages["concept"].status == "done" else 1

    p = _p(args.slug)

    if args.cmd == "concepts":
        _show_concepts(p)
    elif args.cmd == "choose":
        actions.choose_concept(p, args.number)
        pipeline.run(p, until="script")
        if p.script:
            path = _export_script(p)
            print(f"\nScript: {p.script.title} — {p.script.words} words (~{p.script.words / 140:.1f} min)")
            for m in p.stages["script"].info.get("issues", []):
                print(f"  ⚠ {m}")
            print(f"Review: {path}\nEdit it if you like, then: python -m src.studio script-import {p.slug} {path}")
            print(f"Approve: python -m src.studio approve-script {p.slug}")
    elif args.cmd == "script":
        if not p.script:
            print("no script yet")
            return 1
        print(f"# {p.script.title}  (approved={p.script.approved})\n")
        for s in p.script.sections:
            print(f"[{s.heading}]\n{s.text}\n")
        from src.studio.policy import check_script
        for sev, m in check_script(p, p.script):
            print(f"  {sev.upper()}: {m}")
        print(f"(also saved to {_export_script(p)})")
    elif args.cmd == "script-import":
        text = Path(args.file).read_text(encoding="utf-8")
        sections, head, buf = [], "", []
        for line in text.splitlines():
            if line.startswith("## "):
                if buf:
                    sections.append(Section(heading=head, text="\n".join(buf).strip()))
                head, buf = line[3:].strip(), []
            elif line.startswith("# ") or re.match(r"^_.*_$", line.strip()):
                continue
            else:
                buf.append(line)
        if buf and "\n".join(buf).strip():
            sections.append(Section(heading=head, text="\n".join(buf).strip()))
        sections = [s for s in sections if s.text]
        if not sections:
            print("no sections found (use '## Heading' lines)")
            return 1
        p.script.sections, p.script.approved = sections, False
        p.save()
        print(f"imported {len(sections)} sections, {p.script.words} words — re-approve to continue")
    elif args.cmd == "approve-script":
        warns = actions.approve_script(p, force=args.force)
        for w in warns:
            print(f"  ⚠ {w}")
        print("Script approved. Next: python -m src.studio produce", p.slug)
    elif args.cmd == "unapprove-script":
        actions.unapprove_script(p)
    elif args.cmd == "produce":
        pipeline.run(p, until=args.until, ctx=pipeline.Context(log=log))
        _show_status(p)
    elif args.cmd == "import-images":
        from src.studio.images import import_folder
        res = import_folder(p, args.folder)
        for x in res["imported"]:
            print("  ✓", x)
        for x in res["skipped"]:
            print("  · skipped (no scene number):", x)
        print(f"Next: python -m src.studio produce {p.slug}")
    elif args.cmd == "regen":
        ctx = pipeline.Context(log=log, force={args.stage},
                               only_scenes=set(args.scene) if args.scene else None)
        pipeline.invalidate(p, args.stage)
        pipeline.run(p, ctx=ctx)
        _show_status(p)
    elif args.cmd == "sample":
        import shutil
        from src.studio.images import import_folder
        q = p.model_copy(deep=True)
        q.slug = f"{p.slug}-sample"
        if q.dir.exists():
            shutil.rmtree(q.dir)
        q.scenes = q.scenes[: args.scenes]
        q.render.outro_seconds = 0.0
        q.stages = {k: v for k, v in q.stages.items() if k in ("concept", "script", "scenes", "prompts")}
        for d in ("images", "audio", "render", "publish"):
            (q.dir / d).mkdir(parents=True, exist_ok=True)
        for sc in q.scenes:            # carry over any real images already imported
            for f in (p.dir / "images").glob(f"{sc.id}.*"):
                shutil.copyfile(f, q.dir / "images" / f.name)
        q.save()
        if args.images:
            for x in import_folder(q, args.images)["imported"]:
                print("  ✓", x)
        pipeline.run(q, until="render", ctx=pipeline.Context(log=log))
        _show_status(q)
    elif args.cmd == "status":
        _show_status(p)
    elif args.cmd == "approve-publish":
        actions.approve_publish(p)
        print("Approved for publishing. Phase 1 does not upload: use the files in", p.dir / "publish",
              "and", p.dir / "render" / "final.mp4")
    return 0


if __name__ == "__main__":
    sys.exit(main())
