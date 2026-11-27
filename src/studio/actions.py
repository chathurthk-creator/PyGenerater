"""Human decisions (the approval gates) — shared by the CLI and the dashboard."""

from __future__ import annotations

from src.studio.policy import check_script, errors
from src.studio.project import Project, now_iso


def choose_concept(p: Project, number: int) -> None:
    if not p.concepts:
        raise ValueError("no concepts yet — run the concept stage first")
    if not 1 <= number <= len(p.concepts):
        raise ValueError(f"choose 1..{len(p.concepts)}")
    p.chosen_concept = p.concepts[number - 1].id
    p.save()


def approve_script(p: Project, *, force: bool = False) -> list[str]:
    """Approve the script for production. Refuses while rule errors remain,
    unless a human explicitly forces it. Returns the remaining warnings."""
    if not p.script:
        raise ValueError("no script to approve")
    issues = check_script(p, p.script)
    errs = errors(issues)
    if errs and not force:
        raise ValueError("script breaks content rules — edit it or approve with --force:\n- " + "\n- ".join(errs))
    p.script.approved, p.script.approved_at = True, now_iso()
    p.save()
    return [m for s, m in issues if s == "warning"]


def unapprove_script(p: Project) -> None:
    if p.script:
        p.script.approved, p.script.approved_at = False, None
        p.save()


def approve_publish(p: Project) -> None:
    """Final human review. Phase 1 never uploads; this only records approval."""
    st = p.stages.get("render")
    if not st or st.status != "done":
        raise ValueError("render the video first")
    placeholders = [s.id for s in p.scenes if s.image.source == "placeholder"]
    if placeholders:
        raise ValueError(f"scenes still use placeholder images: {', '.join(placeholders)}")
    p.publish.approved, p.publish.approved_at = True, now_iso()
    p.save()
