# PART 1: the data, small and made up
CURRICULUM = {
    "kompetansemaal-kapittel": {
        "kompetansemaalsett": [
            {"kode": "KV1021", "url-data": "https://example.no/KV1021"},
            {"kode": "KV1022", "url-data": "https://example.no/KV1022"},
        ]
    }
}
EMPTY = {"kompetansemaal-kapittel": {"kompetansemaalsett": []}}


# PART 2: your function, fill in the blanks
def get_set_urls(curriculum):
    chapter = curriculum["kompetansemaal-kapittel"]
    sets = chapter["kompetansemaalsett"]
    urls = []
    for item in sets:
        url = item["url-data"]
        urls.append(url)
    return urls


# PART 3: the tests
def test_returns_every_address_in_order():
    assert get_set_urls(CURRICULUM) == ["https://example.no/KV1021", "https://example.no/KV1022"]


def test_returns_empty_list_without_sets():
    assert get_set_urls(EMPTY) == []   
  
