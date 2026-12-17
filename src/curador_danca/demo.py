"""demo.py — deterministic offline demo (fictional archive, fixed data)."""
from .core import curate

DEMO = {
    "targetMinutes": 75, "maxItems": 6, "onlyClearedRights": False,
    "preferredThemes": ["memory"],
    "items": [
        {"id": "D01", "title": "Harbour Reel", "choreographer": "M. Alves", "year": 1938,
         "style": "folk", "region": "North", "durationMin": 9, "format": "16mm film",
         "condition": 38, "rights": "unknown", "rarity": 5, "themes": ["memory", "sea"]},
        {"id": "D02", "title": "Studio Études", "choreographer": "R. Petit", "year": 1962,
         "style": "ballet", "region": "Capital", "durationMin": 14, "format": "video",
         "condition": 72, "rights": "cleared", "rarity": 3, "themes": ["technique"]},
        {"id": "D03", "title": "Concrete Garden", "choreographer": "J. Okafor", "year": 1979,
         "style": "contemporary", "region": "South", "durationMin": 18, "format": "U-matic",
         "condition": 51, "rights": "pending", "rarity": 4, "themes": ["city", "memory"]},
        {"id": "D04", "title": "Pointe & Ribbon", "choreographer": "L. Marchand", "year": 1994,
         "style": "ballet", "region": "Capital", "durationMin": 11, "format": "Betacam",
         "condition": 84, "rights": "cleared", "rarity": 2, "themes": ["technique", "youth"]},
        {"id": "D05", "title": "Riverbed Duet", "choreographer": "A. Sosa", "year": 2008,
         "style": "contemporary", "region": "Riverlands", "durationMin": 13, "format": "file",
         "condition": 93, "rights": "cleared", "rarity": 3, "themes": ["sea", "memory"]},
        {"id": "D06", "title": "Carnival Steps", "choreographer": "Collective Rua", "year": 2016,
         "style": "street", "region": "North", "durationMin": 8, "format": "file",
         "condition": 97, "rights": "cleared", "rarity": 2, "themes": ["city", "youth"]},
        {"id": "D07", "title": "Night Barre", "choreographer": "R. Petit", "year": 1985,
         "style": "ballet", "region": "Capital", "durationMin": 16, "format": "VHS",
         "condition": 44, "rights": "pending", "rarity": 4, "themes": ["memory", "technique"]},
        {"id": "D08", "title": "Tide Line", "choreographer": "A. Sosa", "year": 2023,
         "style": "contemporary", "region": "Riverlands", "durationMin": 10, "format": "file",
         "condition": 99, "rights": "cleared", "rarity": 1, "themes": ["sea"]},
    ],
}


def run_demo():
    return curate(DEMO)


def demo_report(result):
    lines = [
        "ARA 1350 · Dance Curator — demo (fictional archive, offline)",
        f"Archive: {result['archiveSize']} items · programme {result['programmeMinutes']} of "
        f"{result['targetMinutes']} target minutes · {len(result['programme'])} pieces, chronological",
        "",
        "Programme:",
    ]
    for it in result["programme"]:
        lines.append(
            f"  {it['year']} · {it['title']} ({it['style']}, {it['region']}) — "
            f"{it['durationMin']} min, score {it['score']}/100, rights {it['rights']}, "
            f"preservation {it['preservationPriority']}")
        lines.append(f"      context: {it['context']}")
    lines += ["", f"By style: {result['byStyle']} · by decade: {result['byDecade']}",
              f"Rights: {result['rightsSummary']} · urgent preservation: {result['preservation']['urgent']}",
              "", "Gaps & honest notes:"]
    lines += [f"  ! {g}" for g in result["gaps"]] or ["  none"]
    lines += ["", "Honest limits: scores are a curatorial heuristic over the metadata you",
              "type — it watches no video, clears no rights and replaces no archivist."]
    return "\n".join(lines) + "\n"
