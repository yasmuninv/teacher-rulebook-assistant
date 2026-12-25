# PART 1: the data, small and made up
SETS = [
    {
        "kode": "KV1021",
        "kompetansemaal": 
            [
            {"kode": "KM1", "url-data": "https://example.no/KM1"},
            {"kode": "KM2", "url-data": "https://example.no/KM2"},
            ],
    },
    {
        "kode": "KV1022",
        "kompetansemaal": 
            [
            {"kode": "KM3", "url-data": "https://example.no/KM3"},
            ],
    },
]
ALL_URLS = [
    "https://example.no/KM1",
    "https://example.no/KM2",
    "https://example.no/KM3",
]


# PART 2: your function, fill in the blanks
def get_aim_urls(sets):
    urls = []
    for one_set in sets:
        for aim in one_set["kompetansemaal"]:
            urls.append(aim["url-data"])
    return urls


# PART 3: the tests
def test_collects_aims_from_every_set():
    assert get_aim_urls(SETS) == ALL_URLS


def test_returns_empty_list_without_sets():
    assert get_aim_urls([]) == []
