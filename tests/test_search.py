from search import search

def test_finds_something():
    results = search("data validation")
    assert len(results) > 0

def test_results_have_files():
    results = search("splitting code")
    assert "file" in results[0]