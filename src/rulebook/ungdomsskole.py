"""Keep only ungdomsskole: 8., 9. and 10. trinn. Reads the saved files and never changes them."""

import json
from pathlib import Path

from rulebook.grep import file_name
from rulebook.text import pick_text

LANDING = Path("data/landing/grep")
RESULT = Path("data/ungdomsskole/MAT01-06.json")
UNGDOMSSKOLE = ["8. trinn", "9. trinn", "10. trinn"]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def find_trinn(title):
    """'Kompetansemål og vurdering 8. trinn' gives '8. trinn'. Barneskole gives None."""
    for trinn in UNGDOMSSKOLE:
        if title.endswith(" " + trinn):
            return trinn
    return None


def main():
    #folder = sorted(LANDING.iterdir())[-1]  # the newest date
    folder = max(LANDING.iterdir())
    laereplan = read_json(folder / "MAT01-06.json")
    rows = []
    for item in laereplan["kompetansemaal-kapittel"]["kompetansemaalsett"]:
        trinn = find_trinn(item["tittel"])
        if trinn is None:
            continue
        kompetansemaalsett = read_json(folder / file_name(item["url-data"]))
        before = len(rows)
        for link in kompetansemaalsett["kompetansemaal"]:
            kompetansemaal = read_json(folder / file_name(link["url-data"]))
            text = pick_text(kompetansemaal["tittel"]["tekst"])
            rows.append({"trinn": trinn, "kode": kompetansemaal["kode"], "tekst": text})
        print(trinn, len(rows) - before, "kompetansemål")

    RESULT.parent.mkdir(parents=True, exist_ok=True)
    RESULT.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print("saved", len(rows), "in", RESULT)


if __name__ == "__main__":
    main()
