# Visitor corridors
> The way into Bandung a visitor names — a toll gate or a known road — as the wall's first-level grouping.

*Rev 2026-12-02. Plan: none for the original nine; the new `lembang`, `padalarang` and `soreang` come from [`more-cctv-sources.md`](../../2-plans/more-cctv-sources.md), and `cimahi` from [`I05`](../../1-ideas/I05-cimahi-cctv.md). Tasks: BACKEND5, BACKEND7, BACKEND11, BACKEND15, UI3, OWNER1.*

**Status:** draft — 13 corridors built; the new four (`lembang`, `padalarang`, `soreang`, `cimahi`) await the owner review (`OWNER1`).

---

## 1. What it is

`corridors.json` groups cameras into the routes a visitor would say out loud: Tol Pasteur, Tol Buahbatu, Mohamad Toha, Kopo, Ledeng–Setiabudi, Dago, the Alun-Alun–Braga–Asia Afrika loop, Riau, Cibaduyut, and the new Lembang, Padalarang, Cimahi and Soreang. They replace kecamatan as the first-level filter; kecamatan stay reachable for locals. Thirteen corridors cover 171 of the 525 combined cameras; two cameras belong to two corridors.

## 2. How it works

**The file.** An ordered JSON array of `{id, name, cameras: [cameraId…]}`. `id` is lowercase kebab-case, `name` is display text, `cameras` holds ids from `cams.json` or `atcs-…` ids from the ATCS merge. The array order is the order the wall shows: the chip strip renders whatever `/api/corridors` returns, top to bottom. Renaming or reordering is a data edit, not a UI edit.

**The seed.** Members were chosen by camera-name match against the place list in [`_market-and-feasibility.md`](../../../competitor-profiles/_market-and-feasibility.md) §4. The match is deliberately literal, so every membership can be checked against a name:

| Corridor | Cameras | Name match / ATCS addition |
|---|---:|---|
| Tol Pasteur | 12 | `PASTEUR`, `DJUNJUNAN`, `DJUNDJUNAN` — the gate plus Jl Dr Djunjunan; +4 ATCS: VID Paskal ×3, SP Cipaganti |
| Tol Buahbatu | 15 | `BUAH BATU`, `BUAHBATU`, `BUBAT` — gate, Terusan, Kordon, Soeta junction; +4 ATCS: VID Buah Batu ×3, VID Batununggal |
| Mohamad Toha | 10 | `MOCH TOHA`, `MOH TOHA`, `MTOHA` |
| Kopo | 9 | `KOPO` |
| Ledeng–Setiabudi | 10 | `LEDENG`, `SETIABUDI`, `SETIABUDHI` — the Lembang road |
| Dago | 13 | `DAGO` |
| Alun-Alun–Braga–Asia Afrika | 16 | `ALUN-ALUN`, `ALUN ALUN`, `BRAGA`, `ASIA AFRIKA`, minus `UJUNG BERUNG` and `CICENDO`; +1 ATCS: SP Sumatera–Lembong |
| Riau | 13 | `RIAU`, `MARTADINATA`, plus the two `CIKAPAYANG` cameras at the Dago seam |
| Cibaduyut | 4 | `CIBADUYUT` |
| Lembang | 19 | KBB `LEMBANG`, `BETRIX`, `FARMHOUSE`, `DARUL HIKAM`, `UNAI`, `LANGENSARI`, `ORCHID`, `PARATAG`, `INTIMETAL`, `GRAND HOTEL` |
| Padalarang | 23 | KBB `PADALARANG`, `TAGOG`, `CIBURUY`, `CIKAMUNING`, `PURABAYA`, `FLYOVER`, `GIANT`, `SUNDIAL`, `KBP`, `GEDONG 5`, `CIMAREME 1 - PADALARANG` |
| Cimahi | 17 | Cimahi Smart City channels: Kebon Kopi ×2, Baros ×3, Cihanjuang, Cimahi Mall, Sangkuriang, Alun-Alun ×3, Pasar Atas, Bunderan Pemkot ×2, Citeureup, Armed ×2 |
| Soreang | 12 | Kab. Bandung `SP PEMDA`, `TOL SOROJA`, `GADING TUTUKA`, `KOPO SAYATI`, `RANCAMANYAR`, `CIPARAY`, `KATAPANG`, `JEMBATAN TOL GBI`, `POM MINI`, `LASWI` ×2, `HARMONI BATUSARI` |

The Alun-Alun exclusion keeps the corridor on the centre loop: two `ALUN-ALUN` names sit in Cicendo and Ujung Berung, kilometres away. Coordinates were used only for that check, not to pull in nearby cameras with unrelated names.

**ATCS merge.** The 11 ATCS cameras whose names exactly match a Pelindung camera are alternate streams on those tiles, not new corridor members. The 18 ATCS-only angles are added by location: Tol Pasteur gets the three Paskal views and Cipaganti; Tol Buahbatu gets the three Buah Batu views and Batununggal; Alun-Alun gets Sumatera–Lembong. The other ATCS cameras (Gedebage, Samsat, Cihampelas, Cicaheum) stay outside the corridors.

**KBB, Kab. Bandung and Cimahi.** `kbb.json` keeps the **42 of 58** KBB cameras on the Lembang/Padalarang corridors, ids `kbb-<uuid>`; Cililin, Cipatat, Cikalong, Batujajar and other off-corridor cameras are skipped. `kab.json` keeps all **12** Dishub Kab. Bandung cameras, ids `kab-<id>`, on the Soreang corridor. `cimahi.json` keeps all **17** Cimahi Smart City channels, ids `cimahi-<channel>`, on the Cimahi corridor. All three are source-only cameras; none matches a Pelindung name exactly.

**Overlap.** A camera may appear in more than one corridor. The two Cikapayang cameras (`CCTV DAGO 1-CIKAPAYANG 01`, `TM CIKAPAYANG DAGO_04`) are where Jl Riau becomes Jl Dago, so they list in both `riau` and `dago`; `/api/cams` returns `["dago", "riau"]` in file order.

**The API.**

- `GET /api/corridors` → `[{id, name}]` in file order. No other fields, no counts — the wall counts against its visible pool.
- `GET /api/cams` → the merged 525-camera list (436 Pelindung + 18 ATCS-only + 42 KBB + 12 Kab. Bandung + 17 Cimahi). Every camera keeps `kecamatan` and gains `corridors`, an array of ids, `[]` when it belongs to none; ATCS-only ids are `atcs-<id>`, KBB ids `kbb-<uuid>`, Kab. ids `kab-<id>`, Cimahi ids `cimahi-<channel>`.
- `server.py` reads the file per request, the same way it reads `regions.json`. It makes no upstream request for corridor data.

**Missing data.** An id in `corridors.json` that no camera has is simply never matched; an empty or unreadable file yields `[]` and every camera gets `corridors: []`, so the wall falls back to kecamatan-only filtering instead of failing.

**The wall.** `index.html` draws one chip per corridor in that order, with its count from the pool after live-only, and skips a corridor at zero. Clicking a chip filters the grid; clicking it again clears it. The kecamatan select is the second control — choosing a district clears the corridor — and only one group is active. See [`../region-filter/feature.md`](../region-filter/feature.md).

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `corridors.json` | BACKEND | Ordered data; the owner can rename, reorder, add or remove cameras by hand. |
| `server.py` — `load_corridors()`, `corridors_by_camera()`, `GET /api/corridors`, `corridors` on `/api/cams` | BACKEND | No cache of its own; the file is small. |
| `index.html` — corridor chips and the kecamatan select | UI | [`UI3`](../../../TASKS.md); chips in API order, counts from the live pool, one active group. |
| Kecamatan names | BACKEND | Unchanged; see [`../region-map/feature.md`](../region-map/feature.md). |

## 4. Decisions

- **Corridors are data, not code.** The owner reviews the names and membership without an agent or a deploy (`OWNER1`); the UI only trusts the order the API returns.
- **The file order is the screen order.** No sort key, no ranking field. A visitor sees the owner's judgement, and changing it is one edit.
- **Name match, not radius.** Camera names are specific (`TOL PASTEUR`, `BUBAT KORDON`, `SETIABUDI GERLONG`); a distance rule would drag in adjacent junctions whose cameras are not on the corridor. The only coordinate test rejects names that share a word with a distant place.
- **Overlap is allowed.** Cikapayang belongs to both Riau and Dago because the road changes name there, not because the schema needed an example.
- **ATCS-only cameras follow their location.** The Paskal views join Tol Pasteur, the Buah Batu views join Tol Buahbatu, Sumatera–Lembong joins the Alun-Alun loop. The 11 exact ATCS matches are alternate streams, so they do not add a second tile to a corridor.
- **KBB, Kab. Bandung and Cimahi follow their corridors.** The KBB subset is Lembang/Padalarang only; the 12 Kab. Bandung cameras are Soreang; all 17 Cimahi channels are Cimahi. Off-corridor KBB cameras are not in `kbb.json`, so they cannot leak into a chip. Cimahi membership comes from the source, not a name match, because its API has no coordinates.
- **A camera can be in no corridor.** The wall still shows it under `All` and its kecamatan; corridors are a lens, not a partition.
- **Cibiru/Cileunyi is not a corridor.** No exact public camera was found; it stays off the wall until one exists (`more-cctv-sources.md` Q4 C).

## 5. Config and ops

None. Edit `corridors.json` directly; the server reads it on the next request, so no restart is needed. The only rule is that every id in a `cameras` array must exist in the merged list: `cams.json` plus `atcs-…` ids from `atcs.json`. Check with:

```bash
python3 - <<'PY'
import json
cams = {c["id"] for c in json.load(open("cams.json"))}
cams |= {"atcs-" + a["id"] for a in json.load(open("atcs.json"))}
cams |= {k["id"] for k in json.load(open("kbb.json"))}
cams |= {k["id"] for k in json.load(open("kab.json"))}
cams |= {k["id"] for k in json.load(open("cimahi.json"))}
for corridor in json.load(open("corridors.json")):
    missing = [i for i in corridor["cameras"] if i not in cams]
    print(corridor["id"], len(corridor["cameras"]), "missing:", missing)
PY
```

`cams.json` and `atcs.json` are refreshed from their sources, so a camera that disappears upstream leaves a stale id behind. It is harmless — the id matches nothing — but the check above reports it.

To review the names and cameras in one pass (the `OWNER1` task):

```bash
python3 - <<'PY'
import json
cams = {c["id"]: c["cctv_name"].strip() for c in json.load(open("cams.json"))}
for a in json.load(open("atcs.json")):
    cams["atcs-" + a["id"]] = a["name"]
for k in json.load(open("kbb.json")):
    cams[k["id"]] = k["name"]
for k in json.load(open("kab.json")):
    cams[k["id"]] = k["name"]
for k in json.load(open("cimahi.json")):
    cams[k["id"]] = k["name"]
for corridor in json.load(open("corridors.json")):
    print(f'\n{corridor["name"]} ({len(corridor["cameras"])})')
    for cid in corridor["cameras"]:
        print("  ", cams.get(cid, "MISSING " + cid))
PY
```

## 6. Attachments

None.
