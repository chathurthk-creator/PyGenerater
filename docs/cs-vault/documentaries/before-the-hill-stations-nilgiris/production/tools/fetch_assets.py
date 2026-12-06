#!/usr/bin/env python3
"""
Download every still used in the film into assets/images/S##/ and write LICENCE_REGISTER.csv.

Sources: Wikimedia Commons (licence read live from the file page's extmetadata; only public domain,
CC0 and CC BY pass; CC BY-SA / GFDL / NC / ND are refused) and Internet Archive page scans of
public-domain books (Grigg 1880, Rivers 1906, Rice 1898).
Usage: python3 fetch_assets.py
"""
import csv, json, os, re, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
IMG = os.path.join(ROOT, "assets", "images")
UA = {"User-Agent": "CSVaultDocResearch/1.0 (educational documentary research; +https://claude.ai/code)"}
API = "https://commons.wikimedia.org/w/api.php"

# key, scene folder, Commons file title, on-screen label, category
COMMONS = [
    # S01 cold open / S21 today
    ("grass_avalanche", "S01_cold_open", "Avalanche Grasslands - panoramio.jpg", "Present day · Avalanche grasslands, Nilgiris", "present"),
    ("mukurthi_sunset", "S01_cold_open", "Mukurthi NP Sunset.JPG", "Present day · Mukurthi National Park", "present"),
    ("ooty_doddabetta", "S01_cold_open", "Ooty from Doddabetta (49443275968).jpg", "Present day · Ooty from Doddabetta", "present"),
    ("ooty_mist", "S01_cold_open", "Ooty hill view.jpg", "Present day · Ooty", "present"),
    # S02 plateau and communities
    ("nilgiri_bandipur", "S02_todamala", "Nilgiri Hills from Bandipur.jpg", "Present day · the Nilgiris from the plains (Bandipur)", "present"),
    ("nilgiri_mountains", "S02_todamala", "Nilgiri Mountains, India.jpg", "Present day · Nilgiri plateau grassland", "present"),
    ("shola", "S02_todamala", "Cauliflower Shola Forest.jpg", "Present day · shola forest and grassland", "present"),
    ("bourne_plateau", "S02_todamala", "Gezicht op het Nilgirisplateau The land he lives in. The Nilagiri plateau (titel op object), RP-F-2001-7-333-5.jpg", "Archive · The Nilagiri plateau, c. 1863–73 · Rijksmuseum (CC0)", "archive"),
    ("toda_1871", "S02_todamala", "Toda men women 1871.jpg", "Archive · Toda men and women, Madras School of Arts, 1871 · British Library", "archive"),
    ("toda_mund_1913", "S02_todamala", "TodaMund.jpg", "Archive · Toda mund, in E. Thurston, The Madras Presidency (1913)", "archive"),
    ("toda_buffalo_1909", "S02_todamala", "Toda bufalloes in kraal.png", "Archive · Toda buffaloes in a pen, E. Thurston (1909)", "archive"),
    ("badagas_thurston", "S02_todamala", "Badagas.jpg", "Archive · Badagas, E. Thurston (1909)", "archive"),
    ("kurumba_1906", "S02_todamala", "Kurumba man of Nilgiri hills portrait 1906.png", "Archive · Kurumba man, in J. Deniker, The Races of Man (1906)", "archive"),
    ("badaga_toda_rivers", "S02_todamala", "Badaga greeting Toda.png", "Archive · Badaga greeting a Toda, W. H. R. Rivers, The Todas (1906)", "archive"),
    ("toda_hut_1870", "S02_todamala", "Toda people in front of their hut in the Nilgiri Hills (c. 1870).jpg", "Archive · Toda family before their house, c. 1870", "archive"),
    ("bourne_todas_1865", "S02_todamala", "Bourne, Samuel - Bergbauern vom Stamm der Todas in Südindien (Zeno Fotografie).jpg", "Archive · Todas, Samuel Bourne, c. 1865", "archive"),
    ("kitlv_toda_house", "S02_todamala", "KITLV A1430 - Toda huis in Ootacamund in India, KITLV 78720.tiff", "Archive · Todas, Ootacamund (postcard) · Leiden University Library, KITLV", "archive"),
    ("todas_1880s", "S02_todamala", "Todas1880s.jpg", "Archive · Todas, 1880s", "archive"),
    ("rijks_toda_men", "S02_todamala", "Portret van twee onbekende mannen van de Toda-stam afkomstig uit de heuvels van Nilgiris Toda men. Neelgerry hills (titel op object), RP-F-2001-7-1122H-28.jpg", "Archive · Two Toda men, Nilgiris, 19th c. · Rijksmuseum (CC0)", "archive"),
    ("rijks_toda_women", "S02_todamala", "Portret van twee onbekende vrouwen van de Toda-stam afkomstig uit de heuvels van Nilgiris Toda women. Neelgerry hills (titel op object), RP-F-2001-7-1122H-29.jpg", "Archive · Two Toda women, Nilgiris, 19th c. · Rijksmuseum (CC0)", "archive"),
    # S03 1602
    ("dutta_travel_1906", "S03_jesuit_1602", "Travelling in the Nilgiri Hills - Page 199 - History of India Vol 1 (1906).jpg", "Archive · 'Travelling in the Nilgiri Hills', in R. C. Dutt, History of India (1906)", "archive"),
    ("nilgiri_slope", "S03_jesuit_1602", "Nilgiri mountain view.jpg", "Present day · Nilgiri slopes", "present"),
    # S05 surveyors
    ("fort_george_daniell", "S05_surveyors", "Thomas Daniell - South East View of Fort George, Madras - B2000.6.36 - Yale Center for British Art.jpg", "Archive · Fort St George, Madras, Thomas Daniell (1793) · Yale Center for British Art", "archive"),
    ("breeks_map", "S05_surveyors", "Colonial Nilgiri map.jpg", "Archive · Map of the Nilagiri District, in J. W. Breeks (1873)", "archive"),
    ("misty_kotagiri", "S05_surveyors", "Misty hills kotagiri ooty tamilnadu - panoramio.jpg", "Present day · mist over the Nilgiri hills", "present"),
    ("madras_journal_1857", "S05_surveyors", "Madras Journal of Literature and Science (16495849346).jpg", "Archive · Madras Journal of Literature and Science (1857–58) · Biodiversity Heritage Library", "archive"),
    # S06 Sullivan, early Ootacamund
    ("lewis_ooty_1833", "S06_sullivan_town", "Tweeddale Lewis.jpg", "Archive · Ootacamund, engraving by F. C. Lewis, c. 1833", "archive"),
    ("peacocke_ooty", "S06_sullivan_town", "Peacocke-View at Ootacamund Neilgherries, Govt House.jpg", "Archive · View at Ootacamund, S. P. Peacocke, c. 1835–40", "archive"),
    ("stonehouse_1905", "S06_sullivan_town", "Ooty, Front of Stonehouse, 1905.gif", "Archive · Stonehouse, Ootacamund, A. T. W. Penn, 1905", "archive"),
    ("bourne_lake_1864", "S06_sullivan_town", "The Lake, Sunset. Ootacamund - Samuel Bourne - 73 1921 349.png", "Archive · The Lake, Ootacamund, Samuel Bourne, 1864 · RAMM Exeter", "archive"),
    # S10 Kandelmund
    ("kandelmund_1837", "S10_kandelmund", "Kandelmund toda 1837.jpg", "Archive · 'Kandelmund', drawn by R. Barron, published 1837", "archive"),
    ("peacocke_munds", "S10_kandelmund", "Peacocke,Todas & Toda Munds (Habitations) -.jpg", "Archive · Todas and Toda munds, S. P. Peacocke, c. 1835–40", "archive"),
    ("bourne_mund_1869", "S10_kandelmund", "Bourne toda mund1869.jpg", "Archive · Toda mund, Samuel Bourne, 1869 · British Library", "archive"),
    # S15 London
    ("east_india_house", "S15_london", "William Watts - East India House - B1977.14.16544 - Yale Center for British Art.jpg", "Archive · East India House, London, William Watts (1800) · Yale Center for British Art", "archive"),
    # S19 tea, plantations, railway
    ("tea_kotagiri", "S19_tea_railway", "TEA GARDENS,KOTAGIRI,TAMILNADU - panoramio.jpg", "Present day · tea gardens, Kotagiri", "present"),
    ("tea_kotagiri2", "S19_tea_railway", "Tea gardens kotagiri,tamilnadu - panoramio.jpg", "Present day · tea, Kotagiri", "present"),
    ("tea_slopes", "S19_tea_railway", "TEA SLOPES KOTAGIRI HILLS TN - panoramio.jpg", "Present day · tea slopes, Kotagiri", "present"),
    ("ooty_mountain_tea", "S19_tea_railway", "Ooty mountain views.jpg", "Present day · tea near Ooty", "present"),
    ("road_avalanche", "S19_tea_railway", "Road to Avalache - panoramio.jpg", "Present day · plantation trees, road to Avalanche", "present"),
    ("rail_1900", "S19_tea_railway", "Railway to Coonor & Ooty, 1900-01-02..jpg", "Archive · The railway to Coonoor and Ooty, c. 1900 · British Library", "archive"),
    ("nmr_bridge", "S19_tea_railway", "Nilgiri Mountain Railway on Bridge, May 2010.JPG", "Present day · Nilgiri Mountain Railway", "present"),
    ("nmr_steam", "S19_tea_railway", "Steam Locomotive, Nilgiri Mountain Railway, May 2010.JPG", "Present day · Nilgiri Mountain Railway", "present"),
    ("coonoor_1870", "S19_tea_railway", "KITLV 92129 - Unknown - Coonoor in India, as seen from the post office - Around 1870.tif", "Archive · Coonoor, c. 1870 · Leiden University Library, KITLV", "archive"),
    # S20 grassland loss
    ("avalanche_lake", "S20_grassland_loss", "Avalanche-14062016.jpg", "Present day · Avalanche, Nilgiris", "present"),
    ("emerald_avalanche", "S20_grassland_loss", "Panoramic View of Emerald and Avalache - panoramio.jpg", "Present day · Emerald and Avalanche", "present"),
    ("ooty_tea_factory", "S20_grassland_loss", "Ooty from the Tea Factory - panoramio.jpg", "Present day · Ooty", "present"),
    ("pipit", "S20_grassland_loss", "Nilgiri pipit.jpg", "Present day · Nilgiri pipit, a grassland bird", "present"),
    # S21 today
    ("gentle_slopes", "S21_today", "Gentle slopes,kotagiri,tamilnadu - panoramio.jpg", "Present day · Nilgiri hills", "present"),
    ("doddabetta", "S21_today", "Doddabetta-Peak.jpg", "Present day · from Doddabetta", "present"),
    ("nilgiri_hills_vr", "S21_today", "Nilgiri Hills.jpg", "Present day · the Nilgiris", "present"),
    ("kotagiri_view", "S21_today", "Kotagiri view.jpg", "Present day · Kotagiri", "present"),
]

# Internet Archive page scans (book published before 1929; authors died over 70 years ago).
IA = [
    ("grigg_p6", "S06_sullivan_town", "manualofnlagir00grigrich", 25, "Archive · H. B. Grigg, A Manual of the Nilagiri District (1880), p. 6 · Internet Archive"),
    ("grigg_plan_1829", "S07_cantonment_1827", "manualofnlagir00grigrich", 338, "Archive · 'Plan of the Compounds in the Cantonment of Ootacamund, February 1829', in Grigg (1880) · Internet Archive"),
    ("grigg_p290", "S07_cantonment_1827", "manualofnlagir00grigrich", 337, "Archive · Grigg (1880), p. 290 · Internet Archive"),
    ("grigg_p329", "S09_sullivan_letter", "manualofnlagir00grigrich", 378, "Archive · Sullivan's letter of 31 Dec 1829, in Grigg (1880), p. 329 · Internet Archive"),
    ("grigg_p332", "S10_kandelmund", "manualofnlagir00grigrich", 381, "Archive · Grigg (1880), p. 332 · Internet Archive"),
    ("grigg_p335", "S15_london", "manualofnlagir00grigrich", 384, "Archive · Grigg (1880), p. 335 · Internet Archive"),
    ("grigg_p336", "S15_london", "manualofnlagir00grigrich", 385, "Archive · Grigg (1880), p. 336 · Internet Archive"),
    ("grigg_p339", "S16_despatch_1843", "manualofnlagir00grigrich", 388, "Archive · The 1843 despatch, in Grigg (1880), p. 339 · Internet Archive"),
    ("grigg_p340", "S16_despatch_1843", "manualofnlagir00grigrich", 389, "Archive · Grigg (1880), p. 340 · Internet Archive"),
    ("grigg_p341", "S18_land_rules", "manualofnlagir00grigrich", 390, "Archive · Grigg (1880), p. 341 · Internet Archive"),
    ("grigg_p342", "S18_land_rules", "manualofnlagir00grigrich", 391, "Archive · Grigg (1880), p. 342 · Internet Archive"),
    ("rivers_p694", "S04_silence", "todas00rivegoog", 722, "Archive · W. H. R. Rivers, The Todas (1906), p. 694 · Internet Archive"),
    ("rivers_p721", "S03_jesuit_1602", "todas00rivegoog", 749, "Archive · Jesuit report of 1603, trans. in Rivers (1906), p. 721 · Internet Archive"),
    ("rivers_p722", "S03_jesuit_1602", "todas00rivegoog", 750, "Archive · Rivers (1906), p. 722 · Internet Archive"),
    ("ec4_p19", "S04_silence", "epigraphia_carnatica_vol4_mysouoft", 34, "Archive · B. L. Rice, Epigraphia Carnatica IV (1898), introduction p. 19 · Internet Archive"),
]

OK = re.compile(r"^(public domain|pd\b|pd-|cc0|cc by \d|cc-by-\d|cc by$|no restrictions)", re.I)
BAD = re.compile(r"sa|nc|nd|gfdl", re.I)


def get(url, tries=4):
    for a in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
        except Exception as e:
            if a == tries - 1:
                raise
            print("  retry", a + 1, str(e)[:60], flush=True); time.sleep(300)


def save(fn, data):
    """Write atomically and check the file decodes as an image (no empty or partial files left behind)."""
    import io
    from PIL import Image
    Image.open(io.BytesIO(data)).verify()
    tmp = fn + ".part"
    open(tmp, "wb").write(data)
    os.replace(tmp, fn)


def strip(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", str(s) if s is not None else "")).strip()


POOL_DIR = os.environ.get("COMMONS_POOL", "/tmp/claude-0/-home-user-PyGenerater/cfae498d-2281-5e2b-a37f-dadd33523509/scratchpad/nilg_prod/dl")


def commons_info(title):
    """Licence metadata: from the Commons API harvest made earlier this session (commons.py, extmetadata),
    falling back to a live API call. Returns (imageinfo-like dict, metadata dict)."""
    for f in ("img_toda.json", "img_ooty.json", "img_land.json", "img_hist.json"):
        fp = os.path.join(POOL_DIR, f)
        if not os.path.exists(fp): continue
        for x in json.load(open(fp)):
            if x["title"] == "File:" + title:
                ii = dict(url=x["url"], width=x["w"], height=x["h"], mime=x.get("mime", ""))
                md = dict(LicenseShortName=x["licence"], LicenseUrl=x.get("licence_url", ""), Artist=strip(x.get("artist")),
                          DateTimeOriginal=strip(x.get("date")), AttributionRequired="true" if x.get("attribution_required") else "false",
                          Restrictions=strip(x.get("restrictions")))
                return ii, md
    q = dict(action="query", format="json", prop="imageinfo", titles="File:" + title, iiprop="url|size|extmetadata|mime")
    d = json.loads(get(API + "?" + urllib.parse.urlencode(q)))
    page = next(iter(d["query"]["pages"].values()))
    ii = page["imageinfo"][0]
    md = {k: strip(v.get("value")) for k, v in ii.get("extmetadata", {}).items()}
    return ii, md


def std_thumb(url, width, orig_w, name):
    """Wikimedia standard thumbnail URL (sizes allowed under the rate limit: 1920, 3840)."""
    u = url.split("?")[0]
    head, fn = u.rsplit("/", 1)
    base = head.replace("/wikipedia/commons/", "/wikipedia/commons/thumb/")
    low = fn.lower()
    if low.endswith((".tif", ".tiff")):
        return f"{base}/{fn}/lossy-page1-{width}px-{fn}.jpg"
    if low.endswith(".gif") or low.endswith(".png") or low.endswith((".jpg", ".jpeg")):
        return f"{base}/{fn}/{width}px-{fn}"
    return f"{base}/{fn}/{width}px-{fn}.jpg"


def main():
    rp = os.path.join(ROOT, "assets", "images_register.json")
    old = {r["asset_id"]: r for r in json.load(open(rp))} if os.path.exists(rp) else {}
    rows = []
    for key, scene, title, label, cat in ([] if "--ia-only" in sys.argv else COMMONS):
        if key in old and os.path.exists(os.path.join(ROOT, old[key]["file"])):
            rows.append(old[key]); continue
        ii, md = commons_info(title)
        lic = md.get("LicenseShortName", "")
        usable = bool(OK.match(lic)) and not BAD.search(lic.replace("Public domain", ""))
        if not usable:
            print("REFUSED (licence)", lic, title); continue
        w0 = ii["width"]
        is_tif = title.lower().endswith((".tif", ".tiff"))
        if w0 > 3840:
            src = std_thumb(ii["url"], 3840, w0, title)
        elif w0 > 1920 or is_tif:
            src = std_thumb(ii["url"], 1920 if w0 > 1920 else 960, w0, title)
        else:
            src = ii["url"].split("?")[0]          # small file: only the original exists at this size
        ext = os.path.splitext(urllib.parse.urlparse(src).path)[1].lower() or ".jpg"
        od = os.path.join(IMG, scene); os.makedirs(od, exist_ok=True)
        fn = os.path.join(od, key + ext)
        if not os.path.exists(fn):
            print("  get", key, flush=True)
            # first the commons.wikimedia.org thumbnail endpoint (separate from the throttled upload host),
            # then the upload host itself
            tw = 3840 if w0 > 3840 else (1920 if w0 > 1920 else w0)
            alt = ("https://commons.wikimedia.org/w/thumb.php?f=" + urllib.parse.quote(title.replace(" ", "_")) + f"&w={tw}") if tw else None
            try:
                if alt:
                    try:
                        save(fn, get(alt, tries=1)); src = alt
                    except Exception:
                        save(fn, get(src, tries=2))
                else:
                    save(fn, get(src, tries=2))
                time.sleep(6.0)
            except Exception as ex:
                print("  SKIP for now", key, str(ex)[:60], flush=True); time.sleep(60); continue
        rows.append(dict(
            asset_id=key, type="image", scene=scene, file=os.path.relpath(fn, ROOT), category=cat,
            title=title, source_page="https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(title.replace(" ", "_")),
            download_url=src, creator=md.get("Artist", "")[:200], date=md.get("DateTimeOriginal", "")[:80],
            licence=lic, licence_url=md.get("LicenseUrl", ""),
            commercial_use="yes", attribution_required="yes" if md.get("AttributionRequired", "") == "true" or lic.upper().startswith("CC BY") else "no (credited anyway)",
            restrictions=md.get("Restrictions", "") or "none listed", content_id="none known (Commons upload; not a registered work)",
            on_screen_label=label))
        print("ok", key, lic)
    for key, scene, ia, n, label in IA:
        od = os.path.join(IMG, scene); os.makedirs(od, exist_ok=True)
        fn = os.path.join(od, key + ".jpg")
        url = f"https://archive.org/download/{ia}/page/n{n}.jpg"
        if not os.path.exists(fn):
            save(fn, get(url)); time.sleep(0.5)
        rows.append(dict(
            asset_id=key, type="image (page scan)", scene=scene, file=os.path.relpath(fn, ROOT), category="archive",
            title=ia, source_page=f"https://archive.org/details/{ia}/page/n{n}", download_url=url,
            creator={"manualofnlagir00grigrich": "H. B. Grigg (ed.), Madras Government, 1880",
                     "todas00rivegoog": "W. H. R. Rivers (1864–1922), Macmillan, 1906",
                     "epigraphia_carnatica_vol4_mysouoft": "B. Lewis Rice (1837–1927), Mysore Government, 1898"}[ia],
            date={"manualofnlagir00grigrich": "1880", "todas00rivegoog": "1906", "epigraphia_carnatica_vol4_mysouoft": "1898"}[ia],
            licence="Public domain (published before 1929; author died more than 70 years ago)", licence_url="https://archive.org/details/" + ia,
            commercial_use="yes", attribution_required="no (credited anyway)", restrictions="none (scan digitised by the Internet Archive / Microsoft / Google; no rights claimed in the book text)",
            content_id="none known", on_screen_label=label))
        print("ok", key)
    merged = dict(old)
    merged.update({r["asset_id"]: r for r in rows})
    with open(rp, "w") as f:
        json.dump(list(merged.values()), f, indent=1, ensure_ascii=False)
    print(len(rows), "images")


if __name__ == "__main__":
    main()
