import pytest
from utils import extract

def test_scrape_page_with_valid_data(monkeypatch):
    class FakeResponse:
        status_code = 200
        text = """
            <div class="product-details">
                <h3 class="product-title">Test Shirt</h3>
                <span class="price">$20</span>
                <p>Rating: 4.5 / 5</p>
                <p>3 Colors</p>
                <p>Size: M</p>
                <p>Gender: Male</p>
            </div>
        """
        def raise_for_status(self): pass

    monkeypatch.setattr("requests.get", lambda *a, **k: FakeResponse())

    result = extract.scrape_page(1)
    assert isinstance(result, list) and result and isinstance(result[0], dict)

    expected = {
        "Title": "Test Shirt",
        "Price": "$20",
        "Rating": "4.5 ",
        "Colors": "3 Colors",
        "Size": "M",
        "Gender": "Male"
    }

    for k, v in expected.items():
        assert result[0][k] == v
    assert "timestamp" in result[0]

def test_scrape_page_when_no_content(monkeypatch):
    monkeypatch.setattr("requests.get", lambda *a, **k: type('Empty', (), {
        "status_code": 200,
        "text": '<div class="nothing-here"></div>',
        "raise_for_status": lambda self: None
    })())

    assert extract.scrape_page(5) == []

def test_scrape_page_for_second_page(monkeypatch):
    monkeypatch.setattr("requests.get", lambda *a, **k: type('Minimal', (), {
        "status_code": 200,
        "text": '<div class="product-details"></div>',
        "raise_for_status": lambda self: None
    })())

    assert extract.scrape_page(2) is not None

def test_parse_product_with_error():
    class FaultyElement:
        def find(self, *args, **kwargs):
            raise ValueError("Parsing issue")

    assert extract.parse_product(FaultyElement(), "2025-01-01 00:00:00") is None

def test_scrape_all_pages_multiple(monkeypatch):
    def fake_scraper(page):
        if page == 1:
            return [{
                "Title": "Mocked",
                "Price": "$10",
                "Rating": "5",
                "Colors": "Red",
                "Size": "M",
                "Gender": "Unisex",
                "timestamp": "2025-01-01"
            }]
        return []

    monkeypatch.setattr("utils.extract.scrape_page", fake_scraper)
    df_result = extract.scrape_all_pages(start=1, end=3)

    assert not df_result.empty
    assert df_result.shape[0] == 1
