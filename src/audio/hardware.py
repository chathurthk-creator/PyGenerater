"""
Hardware + install-restriction report for the machine that will produce videos.

Standard library only, so it runs on a locked-down office laptop before anything
else is installed:  python -m src.audio hardware  (or scripts/check_hardware.py)

Reports CPU, RAM, GPU(s), disk, OS, Python, FFmpeg, whether packages can be
installed, whether model hosts are reachable, admin rights, and (optionally)
a real Kokoro speed test.
"""

from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path


def _run(cmd: list[str], timeout: int = 15) -> str:
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return (r.stdout or "").strip()
    except Exception:
        return ""


def cpu_info() -> dict:
    name = platform.processor() or ""
    sysname = platform.system()
    if sysname == "Windows":
        out = _run(["powershell", "-NoProfile", "-Command",
                    "Get-CimInstance Win32_Processor | Select-Object -First 1 Name,NumberOfCores,NumberOfLogicalProcessors,MaxClockSpeed | ConvertTo-Json"])
        try:
            d = json.loads(out)
            return {"model": d.get("Name", name).strip(), "cores": d.get("NumberOfCores"),
                    "threads": d.get("NumberOfLogicalProcessors"), "max_mhz": d.get("MaxClockSpeed")}
        except Exception:
            pass
    elif sysname == "Linux":
        try:
            txt = Path("/proc/cpuinfo").read_text()
            for ln in txt.splitlines():
                if ln.startswith("model name"):
                    name = ln.split(":", 1)[1].strip()
                    break
            cores = len({ln for ln in txt.splitlines() if ln.startswith("core id")}) or None
        except Exception:
            cores = None
        return {"model": name, "cores": cores, "threads": os.cpu_count()}
    elif sysname == "Darwin":
        name = _run(["sysctl", "-n", "machdep.cpu.brand_string"]) or name
        return {"model": name, "cores": int(_run(["sysctl", "-n", "hw.physicalcpu"]) or 0) or None,
                "threads": os.cpu_count()}
    return {"model": name, "cores": None, "threads": os.cpu_count()}


def ram_info() -> dict:
    sysname = platform.system()
    gb = lambda b: round(b / 1024 ** 3, 1)
    try:
        if sysname == "Windows":
            import ctypes

            class MEM(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                            ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                            ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                            ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                            ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
            m = MEM()
            m.dwLength = ctypes.sizeof(MEM)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
            return {"total_gb": gb(m.ullTotalPhys), "available_gb": gb(m.ullAvailPhys)}
        if sysname == "Linux":
            kv = {}
            for ln in Path("/proc/meminfo").read_text().splitlines():
                k, v = ln.split(":", 1)
                kv[k] = int(v.strip().split()[0]) * 1024
            return {"total_gb": gb(kv["MemTotal"]), "available_gb": gb(kv.get("MemAvailable", 0))}
        if sysname == "Darwin":
            return {"total_gb": gb(int(_run(["sysctl", "-n", "hw.memsize"]) or 0)), "available_gb": None}
    except Exception as e:
        return {"error": str(e)}
    return {}


def gpu_info() -> list[dict]:
    gpus: list[dict] = []
    nv = _run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"])
    for ln in nv.splitlines():
        if ln.strip():
            name, mem = [x.strip() for x in ln.split(",", 1)]
            gpus.append({"name": name, "vram": mem, "vendor": "NVIDIA", "cuda": True})
    sysname = platform.system()
    if sysname == "Windows":
        out = _run(["powershell", "-NoProfile", "-Command",
                    "Get-CimInstance Win32_VideoController | Select-Object Name,AdapterRAM | ConvertTo-Json"])
        try:
            d = json.loads(out)
            for g in (d if isinstance(d, list) else [d]):
                if not any(g.get("Name", "") == x["name"] for x in gpus):
                    ram = g.get("AdapterRAM") or 0
                    gpus.append({"name": g.get("Name"), "vram": f"{round(ram / 1024**3, 1)} GB (reported)",
                                 "vendor": "", "cuda": False})
        except Exception:
            pass
    elif sysname == "Linux":
        for ln in _run(["lspci"]).splitlines():
            if any(k in ln for k in ("VGA", "3D controller", "Display")):
                gpus.append({"name": ln.split(":", 2)[-1].strip(), "vram": None, "vendor": "", "cuda": False})
    elif sysname == "Darwin":
        out = _run(["system_profiler", "SPDisplaysDataType"])
        for ln in out.splitlines():
            if "Chipset Model" in ln:
                gpus.append({"name": ln.split(":", 1)[1].strip(), "vram": None, "vendor": "Apple", "cuda": False})
    return gpus


def software_info() -> dict:
    ff = shutil.which("ffmpeg")
    ffv = _run([ff, "-version"]).splitlines()[0] if ff else ""
    pip_ok = bool(_run([sys.executable, "-m", "pip", "--version"]))
    admin = None
    try:
        if platform.system() == "Windows":
            import ctypes
            admin = bool(ctypes.windll.shell32.IsUserAnAdmin())
        else:
            admin = (os.geteuid() == 0)
    except Exception:
        pass
    # can we write into the project and a temp dir (some managed PCs block this)?
    writable = {}
    for label, d in (("project", Path(__file__).resolve().parent.parent.parent), ("temp", Path(tempfile.gettempdir()))):
        try:
            with tempfile.NamedTemporaryFile(dir=d, delete=True):
                writable[label] = True
        except Exception:
            writable[label] = False
    return {
        "os": f"{platform.system()} {platform.release()} ({platform.version()})",
        "python": sys.version.split()[0], "python_path": sys.executable,
        "ffmpeg": ffv or None, "pip_available": pip_ok, "admin": admin,
        "ollama": bool(shutil.which("ollama")), "writable": writable,
        "disk_free_gb": round(shutil.disk_usage(Path.cwd()).free / 1024 ** 3, 1),
    }


def network_info() -> dict:
    hosts = {"pypi": "https://pypi.org/simple/", "huggingface": "https://huggingface.co",
             "freesound": "https://freesound.org"}
    out = {}
    for k, url in hosts.items():
        try:
            with urllib.request.urlopen(url, timeout=8) as r:
                out[k] = f"ok ({r.status})"
        except Exception as e:
            out[k] = f"blocked/unreachable ({type(e).__name__})"
    return out


def kokoro_benchmark() -> dict:
    try:
        from src.audio.engines.kokoro import KokoroEngine
        eng = KokoroEngine()
        ok, why = eng.available()
        if not ok:
            return {"skipped": why}
        eng.synthesize("Warm up.", "am_michael")
        txt = ("Long ago, in a city that never slept, a young creator discovered that every screen "
               "hides a door. Tonight, one of them was about to open.")
        t = time.time()
        syn = eng.synthesize(txt, "am_michael")
        el = time.time() - t
        return {"speech_seconds": round(syn.duration, 2), "compute_seconds": round(el, 2),
                "realtime_factor": round(syn.duration / el, 2), "variant": eng.variant}
    except Exception as e:
        return {"error": f"{type(e).__name__}: {e}"}


def verdict(rep: dict) -> list[str]:
    v = []
    ram = (rep.get("ram") or {}).get("total_gb") or 0
    cuda = any(g.get("cuda") for g in rep.get("gpus", []))
    v.append("Voice (Kokoro): OK on CPU." if ram >= 4 else "Voice (Kokoro): low RAM — close other apps.")
    v.append("Emotion voice engine (Chatterbox, later): " +
             ("OK." if (cuda or ram >= 16) else "possible but slow on this machine; use for a few key lines only."))
    v.append("Mixing / FFmpeg assembly: " + ("OK." if rep["software"].get("ffmpeg") else "INSTALL FFmpeg first."))
    if not rep["software"].get("pip_available"):
        v.append("pip is not available — Python packages cannot be installed; ask IT or use a portable Python.")
    if not all(rep["software"].get("writable", {}).values()):
        v.append("Some folders are not writable — run the project from a folder you own (e.g. Documents).")
    if "blocked" in str(rep.get("network", {}).get("huggingface", "")):
        v.append("huggingface.co is blocked — download the Kokoro model on another network once, then copy data/models/.")
    bench = rep.get("kokoro_benchmark", {})
    if bench.get("realtime_factor"):
        v.append(f"Measured Kokoro speed: {bench['realtime_factor']}x real time.")
    return v


def report(bench: bool = False) -> dict:
    rep = {"cpu": cpu_info(), "ram": ram_info(), "gpus": gpu_info(), "software": software_info(),
           "network": network_info(), "time": time.strftime("%Y-%m-%d %H:%M:%S")}
    if bench:
        rep["kokoro_benchmark"] = kokoro_benchmark()
    rep["verdict"] = verdict(rep)
    return rep


def print_report(rep: dict) -> None:
    c, r, s = rep["cpu"], rep["ram"], rep["software"]
    print("=" * 64)
    print(" CS Vault — hardware & install check")
    print("=" * 64)
    print(f" CPU     : {c.get('model')}  ({c.get('cores')} cores / {c.get('threads')} threads)")
    print(f" RAM     : {r.get('total_gb')} GB total, {r.get('available_gb')} GB free")
    for g in rep["gpus"] or [{"name": "none detected"}]:
        print(f" GPU     : {g.get('name')}  {g.get('vram') or ''}{'  [CUDA]' if g.get('cuda') else ''}")
    print(f" OS      : {s['os']}")
    print(f" Python  : {s['python']}  pip={'yes' if s['pip_available'] else 'NO'}  admin={s['admin']}")
    print(f" FFmpeg  : {s['ffmpeg'] or 'NOT FOUND'}")
    print(f" Ollama  : {'installed' if s['ollama'] else 'not installed'}   disk free: {s['disk_free_gb']} GB")
    print(f" Writable: {s['writable']}")
    print(f" Network : {rep['network']}")
    if "kokoro_benchmark" in rep:
        print(f" Kokoro  : {rep['kokoro_benchmark']}")
    print("-" * 64)
    for ln in rep["verdict"]:
        print(" • " + ln)
    print("=" * 64)
