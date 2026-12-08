from urllib.parse import urlparse
 
 
def validate_sources(sources: list) -> list:
    valid = []
 
    for source in sources:
        url = source.get("url", "")
        parsed = urlparse(url)
 
        if (
            parsed.scheme in ("http", "https")
            and parsed.netloc
            and source.get("title")
            and source.get("snippet")
        ):
            valid.append(source)
 
    return valid
