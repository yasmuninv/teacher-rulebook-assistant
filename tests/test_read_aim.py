# PART 1: the data, and a function you already have
def pick_text(texts, lang="nob"):
    by_lang = {entry["spraak"]: entry["verdi"] for entry in texts}
    return by_lang.get(lang, by_lang.get("default"))


AIM = {
    "kode": "KM1",
    "uri": "http://example.no/id/KM1",
    "tittel": {
        "tekst": [
            {"spraak": "default", "verdi": "tal"},
            {"spraak": "nob", "verdi": "tall"},
        ]
    },
}
ROW = {
    "code": "KM1",
    "uri": "http://example.no/id/KM1",
    "text": "tall",
    "valid_from": "2026-08-01",
}


# PART 2: your function, fill in the blanks
def read_aim(aim, valid_from):
    texts = aim["tittel"]["tekst"]
    return {
        "code": aim["kode"],
        "uri": aim["uri"],
        "text": pick_text(texts),
        "valid_from": valid_from,
    }


# PART 3: the tests
def test_makes_one_flat_row():
    assert read_aim(AIM, "2026-08-01") == ROW


def test_uses_the_date_it_is_given():
    assert read_aim(AIM, "2030-01-01")["valid_from"] == "2030-01-01"
