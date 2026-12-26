
import os
import time

import requests

from rulebook.text import pick_text


def get_json(url):
    headers = {"x-api-key": os.environ["GREP_API_KEY"]}
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    time.sleep(1)
    return response.json()

def get_set_urls(curriculum):
    chapter = curriculum["kompetansemaal-kapittel"]
    sets = chapter["kompetansemaalsett"]
    urls = []
    for item in sets:
        url = item["url-data"]
        urls.append(url)
    return urls


def get_aim_urls(sets):
    urls = []
    for one_set in sets:
        for aim in one_set["kompetansemaal"]:
            urls.append(aim["url-data"])
    return urls


def read_aim(aim, valid_from):
    texts = aim["tittel"]["tekst"]
    return {
        "code": aim["kode"],
        "uri": aim["uri"],
        "text": pick_text(texts),
        "valid_from": valid_from,
    }


def file_name(url):
    parts = url.split("/")
    code = parts[-1]
    return code + ".json"


def fetch_all(urls, get, saved):
    for url in urls:
        name = file_name(url)
        if name in saved:
            continue
        saved[name] = get(url)
    return saved
