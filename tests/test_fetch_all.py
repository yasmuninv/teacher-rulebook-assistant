# PART 1: the data, and a function you already have
def file_name(url):
    parts = url.split("/")
    return parts[-1] + ".json"


URLS = ["https://example.no/KM1", "https://example.no/KM2"]


def fake_get(url):
    return "new"


# PART 2: your function, fill in the blanks
def fetch_all(urls, get, saved):
    for url in urls:
        name = file_name(url)
        if name in saved:
            continue 
        saved[name] = get(url)
    return saved


# PART 3: the tests
def test_fetches_everything_the_first_time():
    assert fetch_all(URLS, fake_get, {}) == {"KM1.json": "new", "KM2.json": "new"}


def test_skips_what_is_already_saved():
    assert fetch_all(URLS, fake_get, {"KM1.json": "old"}) == {"KM1.json": "old", "KM2.json": "new"}
