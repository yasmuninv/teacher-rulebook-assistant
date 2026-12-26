import json
from datetime import date
from pathlib import Path

import yaml

from rulebook.grep import fetch_all, file_name, get_aim_urls, get_json, get_set_urls

CONFIG = yaml.safe_load(Path("config/sources.yml").read_text())["grep"]
FOLDER = Path("data/landing/grep") / str(date.today())


def fetch_and_save(url):
    path = FOLDER / file_name(url)
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    data = get_json(url)
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    print("saved", path.name)
    return data


def main():
    FOLDER.mkdir(parents=True, exist_ok=True)
    curriculum = fetch_and_save(CONFIG["base_url"] + "/laereplaner-lk20/" + CONFIG["curriculum"])
    sets = []
    for url in get_set_urls(curriculum):
        sets.append(fetch_and_save(url))
    aims = fetch_all(get_aim_urls(sets), fetch_and_save, {})
    print(len(sets), "sets and", len(aims), "aims")


if __name__ == "__main__":
    main()
