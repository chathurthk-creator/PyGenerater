"""
Review cuts for The Quiet Frequency — Part 2 (English), before the full render.

  sample video : cold open + channel intro + s03 (Ten) + s05 (Nine) + s06 (ORCA sent it), real images
  ending audio : s08–s09 (Why? … the eleven seconds of silence) + s20–s21 + the Part 3 teaser
"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from src.studio import pipeline  # noqa: E402
from src.studio.project import Project, StageState, fingerprint, now_iso  # noqa: E402

SRC = "the-quiet-frequency-part-2"


def copy(src: Project, slug: str, ids: list[str]) -> Project:
    q = src.model_copy(deep=True)
    q.slug = slug
    if q.dir.exists():
        shutil.rmtree(q.dir)
    for d in ("images", "audio", "render", "publish"):
        (q.dir / d).mkdir(parents=True, exist_ok=True)
    q.scenes = [s for s in q.scenes if s.id in ids]
    for sc in q.scenes:
        for f in src.dir.glob(f"images/{sc.image_from or sc.id}.*"):
            shutil.copyfile(f, q.dir / "images" / f"{sc.id}{f.suffix}")
        sc.image_from = None
    q.script.approved, q.script.approved_at = True, now_iso()   # review copy only; the real script approval is untouched
    q.stages = {}
    q.save()
    pipeline._load()
    for name in ("concept", "script", "scenes"):
        st = next(x for x in pipeline.STAGES if x.name == name)
        q.stages[name] = StageState(status="done", fingerprint=fingerprint(st.inputs(q)), updated=now_iso())
    q.save()
    return q


if __name__ == "__main__":
    p = Project.load(SRC)
    s = copy(p, f"{SRC}-audio-sample-v3", ["s03", "s05", "s06"])
    s.render.outro_seconds, s.render.outro_voice = 0.0, None
    s.save()
    pipeline.run(s, until="render", ctx=pipeline.Context(log=print))
    e = copy(p, f"{SRC}-ending-audio", ["s08", "s09", "s20", "s21"])
    e.render.cold_open_voice, e.render.intro_voice, e.render.intro_seconds = None, None, 0.0
    e.save()
    pipeline.run(e, until="sound", ctx=pipeline.Context(log=print))
    print("DONE")
