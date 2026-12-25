def pick_text(texts, lang="nob"):
    default_text = None
    for item in texts:
        if item["spraak"] == lang:
            return item["verdi"]
        if item["spraak"] == "default":
            default_text = item["verdi"]
    return default_text
