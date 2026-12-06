#!/usr/bin/env python3
"""
Shaded-relief base maps from open elevation data (AWS Terrain Tiles, "terrarium" encoding).
Data credit (required): Terrain Tiles, Mapzen / AWS Open Data; SRTM (NASA), and other sources listed at
https://github.com/tilezen/joerd/blob/master/docs/attribution.md

Writes into assets/graphics/:
  relief_south_india.png (+ .json with the lon/lat -> pixel transform)
  relief_nilgiri_plateau.png (+ .json)
  elev_*.npy (elevation grids, metres)
"""
import io, json, math, os, time, urllib.request
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "graphics")
UA = {"User-Agent": "CSVaultDocResearch/1.0 (educational documentary research)"}
URL = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"


def lonlat_to_tile(lon, lat, z):
    n = 2 ** z
    x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x, y


def fetch(z, x, y):
    for a in range(5):
        try:
            d = urllib.request.urlopen(urllib.request.Request(URL.format(z=z, x=x, y=y), headers=UA), timeout=60).read()
            a = np.asarray(Image.open(io.BytesIO(d)).convert("RGB"), np.float32)
            return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
        except Exception:
            time.sleep(2 + 3 * a)
    raise RuntimeError(f"tile {z}/{x}/{y}")


def grid(lon0, lat0, lon1, lat1, z):
    x0, y0 = lonlat_to_tile(lon0, lat1, z)
    x1, y1 = lonlat_to_tile(lon1, lat0, z)
    tx0, ty0, tx1, ty1 = int(x0), int(y0), int(x1), int(y1)
    rows = []
    for ty in range(ty0, ty1 + 1):
        rows.append(np.concatenate([fetch(z, tx, ty) for tx in range(tx0, tx1 + 1)], axis=1))
    E = np.concatenate(rows, axis=0)
    # crop to the requested box
    cx0, cy0 = int((x0 - tx0) * 256), int((y0 - ty0) * 256)
    cx1, cy1 = int((x1 - tx0) * 256), int((y1 - ty0) * 256)
    E = E[cy0:cy1, cx0:cx1]
    tf = dict(z=z, x0=x0, y0=y0, scale=256)  # pixel = (tile - x0)*256
    return E, tf


def hillshade(E, px_m, az=315, alt=40, exag=1.6):
    gy, gx = np.gradient(E * exag, px_m)
    slope = np.pi / 2 - np.arctan(np.hypot(gx, gy))
    aspect = np.arctan2(-gx, gy)
    a, z = math.radians(az), math.radians(alt)
    hs = np.sin(z) * np.sin(slope) + np.cos(z) * np.cos(slope) * np.cos(a - aspect)
    return np.clip(hs, 0, 1)


def colorize(E, hs, hi=1800.0):
    land = E > 0
    h = np.clip(E / 2600.0, 0, 1)
    base = np.stack([24 + 40 * h, 30 + 38 * h, 28 + 26 * h], -1)        # slate-green ramp
    shade = (0.35 + 0.9 * hs)[..., None]
    rgb = base * shade
    # highland tint (plateau): warm grass tone above `hi`
    t = np.clip((E - (hi - 300)) / 600.0, 0, 1)[..., None]
    rgb = rgb * (1 - 0.55 * t) + np.array([150, 132, 84]) * shade * 0.55 * t
    sea = np.array([10, 16, 24])
    rgb = np.where(land[..., None], rgb, sea)
    return np.clip(rgb, 0, 255).astype(np.uint8)


def build(name, box, z):
    E, tf = grid(*box, z)
    lat_mid = (box[1] + box[3]) / 2
    px_m = 40075016.7 * math.cos(math.radians(lat_mid)) / (256 * 2 ** z)
    hs = hillshade(E, px_m)
    rgb = colorize(E, hs)
    os.makedirs(OUT, exist_ok=True)
    Image.fromarray(rgb).save(os.path.join(OUT, f"relief_{name}.png"))
    np.save(os.path.join(OUT, f"elev_{name}.npy"), E.astype(np.float32))
    json.dump(dict(tf, box=box, w=E.shape[1], h=E.shape[0]), open(os.path.join(OUT, f"relief_{name}.json"), "w"))
    print(name, E.shape, float(E.max()))


def to_px(meta, lon, lat):
    x, y = lonlat_to_tile(lon, lat, meta["z"])
    return (x - meta["x0"]) * 256, (y - meta["y0"]) * 256


if __name__ == "__main__":
    build("south_india", (73.0, 7.6, 81.0, 16.4), 8)
    build("nilgiri_plateau", (76.30, 11.10, 77.10, 11.62), 12)
