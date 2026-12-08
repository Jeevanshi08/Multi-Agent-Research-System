from app.core.validation import validate_sources
 
 
def test_valid_source():
    sources = [{
        "title": "Example",
        "url": "https://example.com",
        "snippet": "Research evidence"
    }]
    assert len(validate_sources(sources)) == 1
 
 
def test_invalid_source():
    sources = [{
        "title": "Invalid",
        "url": "javascript:alert(1)",
        "snippet": "Invalid URL"
    }]
    assert validate_sources(sources) == []
 
 
def test_missing_fields():
    assert validate_sources([{"url": "https://example.com"}]) == []
