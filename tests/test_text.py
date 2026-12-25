from rulebook.text import pick_text

data = [
    {"spraak": "nob", "verdi": "tall"},
    {"spraak": "default", "verdi": "tal"},
]


def test_pick_text_returns_bokmal():
    result = pick_text(data)
    assert result == "tall"


def test_pick_text_falls_back_to_default():
    result = pick_text(data, lang="eng")
    assert result == "tal"
