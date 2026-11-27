"""
Story content rules for CS Vault (separate from the kids policy).

Goals: never present fiction as real news; never put real people into invented
events; only state real-world facts that come from the project's sources; stay
inside YouTube advertiser-friendly limits for suspense/thriller content.

check_script() returns issues: ("error" | "warning", message). Errors block
script approval until fixed (or explicitly overridden by a human).
"""

from __future__ import annotations

import re

from src.studio.project import FactStatus, Project, Script

# Phrases that frame fiction as reported fact.
NEWS_FRAMING = (
    "breaking news", "this is a true story", "true story", "this really happened",
    "based on real events", "based on a true story", "confirmed by officials",
    "officials confirmed", "scientists confirmed", "experts confirmed",
    "according to reports", "reports confirm", "leaked documents prove",
    "the government is hiding", "this is not fiction",
)

# Advertiser-unfriendly / unsafe detail (suspense is fine; graphic detail is not).
UNSAFE = (
    "gore", "dismember", "decapitat", "suicide", "self-harm", "self harm",
    "how to make a bomb", "child abuse", "sexual assault", "torture",
)

DISCLAIMER_ORIGINAL = ("This story is fiction. Characters, events and organisations are invented; "
                       "any resemblance to real people is coincidental.")
DISCLAIMER_INSPIRED = ("A fictional story inspired by real developments. The characters and events are "
                       "invented; real-world facts referenced are listed with sources in the description.")


def disclaimer_for(project: Project) -> str:
    return DISCLAIMER_INSPIRED if project.inspiration.kind == "event_inspired" else DISCLAIMER_ORIGINAL


def _hits(text: str, terms: tuple[str, ...]) -> list[str]:
    low = text.lower()
    return sorted({t for t in terms if re.search(rf"(?<![a-z]){re.escape(t)}", low)})


def check_script(project: Project, script: Script, real_people: list[str] | None = None) -> list[tuple[str, str]]:
    issues: list[tuple[str, str]] = []
    text = f"{script.title}\n{script.hook}\n{script.text}"
    for h in _hits(text, NEWS_FRAMING):
        issues.append(("error", f"frames fiction as fact: “{h}”"))
    for h in _hits(text, UNSAFE):
        issues.append(("warning", f"sensitive/advertiser-unfriendly term: “{h}” — keep it non-graphic"))
    for name in real_people or []:
        if name.strip():
            issues.append(("error", f"real person in a fictional story: {name} — replace with an invented character"))
    facts = {f.id: f for f in project.inspiration.facts}
    for fid in script.real_facts_used:
        f = facts.get(fid)
        if f is None:
            issues.append(("error", f"script cites unknown fact id {fid!r}"))
        elif f.status == FactStatus.unverified:
            issues.append(("error", f"fact {fid} is unverified and cannot be stated as true"))
    if not script.disclaimer.strip():
        issues.append(("error", "missing fiction disclaimer"))
    return issues


def errors(issues: list[tuple[str, str]]) -> list[str]:
    return [m for sev, m in issues if sev == "error"]
