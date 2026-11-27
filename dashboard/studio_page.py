"""
CS Vault Studio page (Phase 1) — a thin UI over src/studio.

Everything here calls the same functions as the CLI; long work (story model,
rendering) runs as a background `python -m src.studio ...` process with a live
log, so the dashboard never blocks. No upload or publishing happens here.
"""

from __future__ import annotations

import subprocess
import sys
from datetime import datetime
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "data" / "studio_runs"
GENRES = ["mystery", "suspense", "sci_fi", "psychological_thriller", "event_inspired"]


def _bg(args: list[str], label: str) -> None:
    RUNS.mkdir(parents=True, exist_ok=True)
    log = RUNS / f"{datetime.now():%Y%m%d_%H%M%S}.log"
    fh = open(log, "w", encoding="utf-8")
    proc = subprocess.Popen([sys.executable, "-u", "-m", "src.studio", *args], cwd=ROOT,
                            stdout=fh, stderr=subprocess.STDOUT)
    st.session_state.setdefault("studio_runs", []).append({"proc": proc, "log": str(log), "label": label})


def _runs_panel() -> bool:
    runs = st.session_state.get("studio_runs", [])
    busy = False
    for r in reversed(runs[-3:]):
        done = r["proc"].poll() is not None
        busy |= not done
        icon = "✅" if done and r["proc"].returncode == 0 else ("❌" if done else "⏳")
        with st.expander(f"{icon} {r['label']}", expanded=not done):
            try:
                txt = Path(r["log"]).read_text(encoding="utf-8")[-4000:]
            except Exception:
                txt = ""
            st.code(txt or "(starting…)", language=None)
            if not done and st.button("Refresh", key=f"rf_{r['log']}"):
                st.rerun()
    return busy


def page_studio() -> None:
    from src.studio import actions
    from src.studio.policy import check_script
    from src.studio.project import Project, list_projects

    st.markdown("## 🎞️ CS Vault Studio")
    st.caption("Idea → script (you approve) → scenes → images (you import) → narration → sound → render → "
               "package → you review. Nothing is uploaded automatically.")
    busy = _runs_panel()

    with st.expander("➕ New story", expanded=not list_projects()):
        with st.form("new_story"):
            idea = st.text_area("Story idea", placeholder="A remote radio telescope picks up a countdown hidden in the static")
            c1, c2, c3 = st.columns(3)
            genre = c1.selectbox("Genre", GENRES, index=2)
            minutes = c2.slider("Length (minutes)", 3.0, 5.0, 4.0, 0.5)
            llm = c3.selectbox("Story model", ["auto", "gemini", "ollama"],
                               help="gemini = free tier (free key) · ollama = local, free · auto = Gemini if a key is set")
            if st.form_submit_button("Generate concepts", type="primary", disabled=busy) and idea.strip():
                _bg(["new", idea.strip(), "--genre", genre, "--minutes", str(minutes), "--llm", llm],
                    f"New story: {idea.strip()[:40]}")
                st.rerun()

    projects = list_projects()
    if not projects:
        st.info("No projects yet.")
        return
    labels = {f"{x['title'][:60]}  ·  {x['slug']}": x["slug"] for x in projects}
    slug = labels[st.selectbox("Project", list(labels))]
    p = Project.load(slug)

    # stage strip
    from src.studio.pipeline import stage_names
    icons = {"done": "✅", "running": "⏳", "failed": "❌", "blocked": "⏸️", "pending": "▫️"}
    st.markdown(" ".join(f"{icons.get(p.stages[n].status if n in p.stages else 'pending')} {n}"
                         for n in stage_names()))
    for n, s in p.stages.items():
        if s.status in ("failed", "blocked") and s.error:
            (st.error if s.status == "failed" else st.warning)(f"**{n}**: {s.error}")

    tabs = st.tabs(["1 · Concept", "2 · Script", "3 · Scenes & images", "4 · Video", "5 · Publish package"])

    with tabs[0]:
        for i, c in enumerate(p.concepts, 1):
            chosen = c.id == p.chosen_concept
            st.markdown(f"**{i}. {c.title}** {'✅' if chosen else ''}  \n{c.logline}  \n_Hook:_ {c.hook}")
            if not chosen and st.button(f"Choose concept {i} → write script", key=f"ch{i}", disabled=busy):
                _bg(["choose", slug, str(i)], f"Writing script: {c.title[:40]}")
                st.rerun()

    with tabs[1]:
        if not p.script:
            st.info("Choose a concept first.")
        else:
            s = p.script
            st.markdown(f"### {s.title}  \n{s.words} words · ~{s.words / 140:.1f} min · "
                        f"{'✅ approved' if s.approved else '⏸️ not approved'}")
            st.caption(s.disclaimer)
            for sev, m in check_script(p, s):
                (st.error if sev == "error" else st.warning)(m)
            draft = "\n\n".join(f"## {x.heading or '—'}\n{x.text}" for x in s.sections)
            edited = st.text_area("Edit the script (keep the '## Heading' lines)", draft, height=420)
            c1, c2 = st.columns(2)
            if c1.button("Save edits", disabled=edited == draft):
                from src.studio.project import Section
                secs, head, buf = [], "", []
                for line in edited.splitlines():
                    if line.startswith("## "):
                        if "\n".join(buf).strip():
                            secs.append(Section(heading=head, text="\n".join(buf).strip()))
                        head, buf = line[3:].strip(), []
                    else:
                        buf.append(line)
                if "\n".join(buf).strip():
                    secs.append(Section(heading=head, text="\n".join(buf).strip()))
                p.script.sections, p.script.approved = secs, False
                p.save()
                st.success("Saved — approve again to continue.")
                st.rerun()
            if not s.approved and c2.button("✅ Approve script", type="primary"):
                try:
                    actions.approve_script(p)
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

    with tabs[2]:
        if not p.scenes:
            st.info("Scenes appear after the script is approved and production starts.")
        else:
            ph = sum(1 for x in p.scenes if x.image.source != "imported")
            st.caption(f"{len(p.scenes)} scenes · {ph} still need an image. Generate each image with any tool "
                       f"(16:9, ≥1920×1080) using its prompt, then upload it here.")
            for sc in p.scenes:
                c1, c2 = st.columns([1, 2])
                if sc.image.path and (p.dir / sc.image.path).exists():
                    c1.image(str(p.dir / sc.image.path), caption=f"{sc.id} · {sc.image.source}")
                up = c1.file_uploader(f"Image for {sc.id}", type=["png", "jpg", "jpeg", "webp"], key=f"up_{sc.id}")
                if up is not None:
                    for old in (p.dir / "images").glob(f"{sc.id}.*"):
                        old.unlink()
                    (p.dir / "images" / f"{sc.id}{Path(up.name).suffix.lower()}").write_bytes(up.getvalue())
                    c1.success("saved — run Produce to use it")
                c2.markdown(f"**{sc.id}** · {sc.mood} · {sc.motion} · {sc.transition}"
                            f"{' · ' + str(round(sc.duration, 1)) + 's' if sc.duration else ''}  \n> {sc.narration}")
                c2.code(sc.image.prompt or sc.visual, language=None)
                if c2.button(f"Re-narrate {sc.id}", key=f"rn_{sc.id}", disabled=busy):
                    _bg(["regen", slug, "narration", "--scene", sc.id], f"Re-narrate {sc.id}")
                    st.rerun()
                st.divider()

    with tabs[3]:
        c1, c2 = st.columns(2)
        if c1.button("▶ Produce / update video", type="primary", disabled=busy or not (p.script and p.script.approved)):
            _bg(["produce", slug], f"Produce: {slug}")
            st.rerun()
        from src.studio.pipeline import stage_names as _sn
        stg = c2.selectbox("Redo a stage", _sn()[2:], index=_sn()[2:].index("render"))
        if c2.button("Redo stage", disabled=busy):
            _bg(["regen", slug, stg], f"Redo {stg}: {slug}")
            st.rerun()
        final = p.dir / "render" / "final.mp4"
        if final.exists():
            info = p.stages.get("render").info if p.stages.get("render") else {}
            if info.get("preview_only"):
                st.warning(f"Preview: {info.get('placeholders')} scene(s) still use placeholder images.")
            st.video(str(final))
            st.download_button("⬇ Download MP4", final.read_bytes(), file_name=f"{slug}.mp4", mime="video/mp4")
            srt = p.dir / "render" / "subtitles.srt"
            if srt.exists():
                st.download_button("⬇ Subtitles (.srt)", srt.read_bytes(), file_name=f"{slug}.srt")

    with tabs[4]:
        pub = p.publish
        if not pub.titles:
            st.info("The package is created after the render.")
        else:
            if pub.thumbnail_path and (p.dir / pub.thumbnail_path).exists():
                st.image(str(p.dir / pub.thumbnail_path), caption="Thumbnail (1280×720)")
            st.markdown("**Title options**\n" + "\n".join(f"- {t}" for t in pub.titles))
            st.text_area("Description", pub.description, height=260)
            st.markdown("**Tags:** " + ", ".join(pub.tags))
            st.markdown("**Shorts ideas**\n" + "\n".join(f"- {t}" for t in pub.shorts_ideas))
            st.caption("YouTube settings to use: Made for Kids = No · Altered or synthetic content = Yes · "
                       "upload subtitles.srt as captions.")
            if pub.approved:
                st.success(f"Approved for publishing ({pub.approved_at}). Upload manually in YouTube Studio.")
            elif st.button("✅ Approve for publishing (no upload)"):
                try:
                    actions.approve_publish(p)
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))
