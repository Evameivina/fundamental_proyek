import pandas as pd
import pytest
from utils import load

def test_csv_saving_creates_file(tmp_path):
    sample_data = {
        "Title": ["Test Shirt"],
        "Price": [320000],
        "Rating": [4.5],
        "Colors": [3],
        "Size": ["M"],
        "Gender": ["Male"],
        "timestamp": ["2025-05-14 15:00:00"]
    }
    df = pd.DataFrame(sample_data)
    output_file = tmp_path / "output_test.csv"
    load.save_to_csv(df, str(output_file))

    assert output_file.is_file()

    result_df = pd.read_csv(output_file)
    assert len(result_df) == 1
    assert result_df.loc[0, "Title"] == "Test Shirt"

def test_csv_saving_failure(monkeypatch):
    dummy_df = pd.DataFrame({"example": [123]})

    def raise_io_error(*args, **kwargs):
        raise IOError("Simulated write failure")

    monkeypatch.setattr(dummy_df, "to_csv", raise_io_error)

    with pytest.raises(IOError, match="Simulated write failure"):
        load.save_to_csv(dummy_df, "any_file.csv")
