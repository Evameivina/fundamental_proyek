import pandas as pd
from utils import transform

def test_process_transformation():
    data = pd.DataFrame([
        {"Title": "Test Shirt", "Price": "$20", "Rating": "4.5 / 5", "Colors": "3 Colors", "Size": "Size: M", "Gender": "Gender: Male", "timestamp": "2025-05-14 15:00:00"},
        {"Title": None, "Price": "$10", "Rating": None, "Colors": None, "Size": "Size: XL", "Gender": None, "timestamp": "2025-05-14 15:00:00"},
        {"Title": "Another Shirt", "Price": "$30", "Rating": "3.8 / 5", "Colors": "2 Colors", "Size": "Size: S", "Gender": "Gender: Female", "timestamp": "2025-05-14 15:00:00"},
        {"Title": "Test Shirt", "Price": "$20", "Rating": "4.5 / 5", "Colors": "3 Colors", "Size": "Size: M", "Gender": "Gender: Male", "timestamp": "2025-05-14 15:00:00"},
        {"Title": "Unknown Product", "Price": "Price Unavailable", "Rating": "Invalid Rating", "Colors": "None", "Size": "Size: L", "Gender": "Gender: Female", "timestamp": "2025-05-14 15:00:00"}
    ])

    result_df = transform.clean_data(data)

    assert result_df.shape[0] == 2

    expected_prices = [320000.0, 480000.0]
    expected_ratings = [4.5, 3.8]
    expected_colors = [3, 2]
    expected_sizes = ["M", "S"]
    expected_genders = ["Male", "Female"]

    for i in range(2):
        assert result_df.iloc[i]["Price"] == expected_prices[i]
        assert result_df.iloc[i]["Rating"] == expected_ratings[i]
        assert result_df.iloc[i]["Colors"] == expected_colors[i]
        assert result_df.iloc[i]["Size"] == expected_sizes[i]
        assert result_df.iloc[i]["Gender"] == expected_genders[i]

    assert pd.api.types.is_datetime64_dtype(result_df["timestamp"])


def test_unprocessable_rows_removed():
    messy_input = pd.DataFrame([
        {"Title": "Unlisted", "Price": "Unavailable", "Rating": "?", "Colors": None, "Size": None, "Gender": None, "timestamp": "2025-05-14 15:00:00"},
        {"Title": None, "Price": "", "Rating": "", "Colors": "", "Size": "", "Gender": "", "timestamp": "2025-05-14 15:00:00"},
        {"Title": "Invalid", "Price": None, "Rating": None, "Colors": "0 Colors", "Size": "", "Gender": "", "timestamp": "2025-05-14 15:00:00"}
    ])

    cleaned = transform.clean_data(messy_input)
    assert cleaned.shape[0] == 0
