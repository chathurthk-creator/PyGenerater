"""Pick the story-writing model. Costs are explicit:

  gemini   online-free (Google AI Studio free tier; needs a free key; limits apply)
  ollama   local-free  (needs Ollama running on this computer)
  fake     tests only
  fixture:<file.json>  replay canned responses (offline demo)

`auto` = Gemini when a key is configured, else Ollama when reachable.
"""

from __future__ import annotations

LLM_COSTS = {"gemini": "online-free (free tier; paid only if you enable billing)",
             "ollama": "local-free", "fake": "test only"}


def select_llm(name: str = "auto"):
    from src.config import config
    from src.llm import GeminiLLM, OllamaLLM

    if (name or "").startswith("fixture:"):           # canned responses (demo / offline)
        import json
        from pathlib import Path
        from src.llm import FakeLLM
        return FakeLLM(json.loads(Path(name.split(":", 1)[1]).read_text(encoding="utf-8")))
    name = (name or "auto").lower()
    if name == "gemini":
        return GeminiLLM()
    if name == "ollama":
        return OllamaLLM()
    if name == "fake":
        raise RuntimeError("the fake LLM must be injected by the caller (tests)")
    if config.GEMINI_API_KEY:
        return GeminiLLM()
    o = OllamaLLM()
    if o.available():
        return o
    raise RuntimeError("No story model available: set GEMINI_API_KEY (free key from "
                       "https://aistudio.google.com/apikey) or start Ollama "
                       "(`ollama serve` + `ollama pull llama3.1:8b`).")
