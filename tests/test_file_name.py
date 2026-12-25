# PART 1: the data, small and made up
URL = "https://example.no/v1/aims/KM13228"


# PART 2: your function, fill in the blanks
def file_name(url):
    parts = url.split("/")
    code = parts[-1]
    return code + ".json"


# PART 3: the tests
def test_uses_the_last_part_of_the_address():
    assert file_name(URL) == "KM13228.json"


def test_works_for_a_short_address():
    assert file_name("https://example.no/KV1021") == "KV1021.json"
