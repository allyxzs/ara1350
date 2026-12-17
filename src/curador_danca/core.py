"""core.py — ARA 1350 Dance Curator (Curador de Dança).

Selects and contextualises a dance archive: each item (recording, score,
photograph set, costume note...) is scored for condition, rarity, rights and
historical depth; a programme is then assembled greedily under a duration
budget, favouring style/theme diversity, with preservation and rights gaps
reported honestly. Pure stdlib, offline, deterministic.
"""
from __future__ import annotations

import json
from collections import Counter

REFERENCE_YEAR = 2026
RIGHTS = ("cleared", "pending", "unknown")

ERA_NOTES = [
    (1900, "pre-1900 roots: reconstruct from notation and photographs, expect gaps"),
    (1945, "early modern era: film is rare, oral history carries the steps"),
    (1970, "post-war companies: broadcast recordings begin, rights often tangled"),
    (1995, "video era: tapes degrade fast, digitisation is urgent"),
    (2010, "digital transition: files exist but formats and metadata vary"),
    (9999, "contemporary: born-digital, document the process, not only the show"),
]


class DanceError(ValueError):
    pass


def _num(v, field, lo, hi):
    if not isinstance(v, (int, float)) or isinstance(v, bool) or not lo <= v <= hi:
        raise DanceError(f"{field} must be a number between {lo} and {hi}")
    return v


def validate_item(raw, i):
    if not isinstance(raw, dict):
        raise DanceError(f"items[{i}] must be an object")
    for f in ("id", "title", "style"):
        if not isinstance(raw.get(f), str) or not raw[f].strip():
            raise DanceError(f"items[{i}].{f} is required")
    rights = raw.get("rights", "unknown")
    if rights not in RIGHTS:
        raise DanceError(f"items[{i}].rights must be one of {RIGHTS}")
    themes = raw.get("themes", [])
    if not isinstance(themes, list) or not all(isinstance(t, str) for t in themes):
        raise DanceError(f"items[{i}].themes must be a list of strings")
    return {
        "id": raw["id"].strip(),
        "title": raw["title"].strip(),
        "choreographer": str(raw.get("choreographer", "unknown")).strip() or "unknown",
        "year": int(_num(raw.get("year", REFERENCE_YEAR), f"items[{i}].year", 1500, REFERENCE_YEAR)),
        "style": raw["style"].strip(),
        "region": str(raw.get("region", "unknown")).strip() or "unknown",
        "durationMin": float(_num(raw.get("durationMin", 10), f"items[{i}].durationMin", 0.5, 600)),
        "format": str(raw.get("format", "video")).strip() or "video",
        "condition": float(_num(raw.get("condition", 70), f"items[{i}].condition", 0, 100)),
        "rights": rights,
        "rarity": int(_num(raw.get("rarity", 3), f"items[{i}].rarity", 1, 5)),
        "themes": [t.strip() for t in themes if t.strip()],
    }


def era_note(year):
    for limit, note in ERA_NOTES:
        if year < limit:
            return note
    return ERA_NOTES[-1][1]


def score_item(item):
    """0-100 curatorial score with an auditable breakdown."""
    age = REFERENCE_YEAR - item["year"]
    parts = {
        "condition": round(item["condition"] * 0.30, 1),          # max 30
        "rarity": item["rarity"] * 6,                              # max 30
        "rights": {"cleared": 20, "pending": 8, "unknown": 0}[item["rights"]],
        "historicalDepth": round(min(20, age / 6), 1),             # max 20
    }
    return round(sum(parts.values()), 1), parts


def curate(raw):
    if isinstance(raw, list):
        raw = {"items": raw}
    if not isinstance(raw, dict) or not isinstance(raw.get("items"), list) or not raw["items"]:
        raise DanceError("input must be a list of items or {items: [...], targetMinutes?, ...}")
    if len(raw["items"]) > 500:
        raise DanceError("items: at most 500")
    items = [validate_item(x, i) for i, x in enumerate(raw["items"])]
    ids = [x["id"] for x in items]
    if len(set(ids)) != len(ids):
        raise DanceError("item ids must be unique")
    target = float(_num(raw.get("targetMinutes", 75), "targetMinutes", 5, 600))
    max_items = int(_num(raw.get("maxItems", 8), "maxItems", 1, 50))
    only_cleared = bool(raw.get("onlyClearedRights", False))
    preferred = [str(s).lower() for s in raw.get("preferredStyles", [])]
    preferred_themes = [str(s).lower() for s in raw.get("preferredThemes", [])]

    for it in items:
        it["score"], it["scoreParts"] = score_item(it)
        it["context"] = era_note(it["year"])
        it["preservationPriority"] = (
            "urgent" if it["condition"] < 40 else "soon" if it["condition"] < 65 else "stable")

    pool = [it for it in items if not only_cleared or it["rights"] == "cleared"]
    selected, used_styles, used_themes, total = [], Counter(), Counter(), 0.0
    # Greedy by adjusted score per minute; diversity bonus decays per repeat.
    while len(selected) < max_items:
        best, best_key = None, None
        for it in pool:
            if it in selected or total + it["durationMin"] > target:
                continue
            adj = it["score"]
            adj += 8 if used_styles[it["style"]] == 0 else -4 * used_styles[it["style"]]
            adj += 3 * sum(1 for t in it["themes"] if used_themes[t] == 0)
            if it["style"].lower() in preferred:
                adj += 6
            if any(t.lower() in preferred_themes for t in it["themes"]):
                adj += 5
            key = adj / max(1.0, it["durationMin"] ** 0.5)
            if best_key is None or key > best_key or (key == best_key and it["id"] < best["id"]):
                best, best_key = it, key
        if best is None:
            break
        selected.append(best)
        total += best["durationMin"]
        used_styles[best["style"]] += 1
        for t in best["themes"]:
            used_themes[t] += 1
    # Programme order: chronological, so the audience travels through time.
    programme = sorted(selected, key=lambda x: (x["year"], x["id"]))

    gaps = []
    all_styles = {it["style"] for it in items}
    missing = sorted(all_styles - set(used_styles))
    if missing:
        gaps.append(f"styles in the archive but not in the programme: {', '.join(missing)}")
    pending = [it["id"] for it in programme if it["rights"] != "cleared"]
    if pending:
        gaps.append(f"programme items without cleared rights: {', '.join(pending)} — clear before public screening")
    fragile = [it["id"] for it in items if it["preservationPriority"] == "urgent"]
    if fragile:
        gaps.append(f"urgent preservation (condition < 40): {', '.join(fragile)}")
    if total < target * 0.7:
        gaps.append(f"programme fills only {round(total,1)} of {target} target minutes — widen the pool or the budget")

    def counts(key):
        return dict(sorted(Counter(it[key] for it in items).items()))

    return {
        "archiveSize": len(items),
        "targetMinutes": target,
        "programmeMinutes": round(total, 1),
        "programme": programme,
        "notSelected": [it["id"] for it in items if it not in selected],
        "byStyle": counts("style"),
        "byRegion": counts("region"),
        "byDecade": dict(sorted(Counter(f"{it['year'] // 10 * 10}s" for it in items).items())),
        "rightsSummary": {r: sum(1 for it in items if it["rights"] == r) for r in RIGHTS},
        "preservation": {p: [it["id"] for it in items if it["preservationPriority"] == p]
                         for p in ("urgent", "soon", "stable")},
        "gaps": gaps,
        "referenceYear": REFERENCE_YEAR,
    }


def load_json(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        raise DanceError(f"invalid JSON: {e}") from e
