import pandas as pd
import re

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    def parse_price(val):
        if pd.isna(val) or val == "Price Unavailable":
            return None
        m = re.search(r"\$(\d+(?:\.\d+)?)", val)
        return float(m.group(1)) * 16000 if m else None  

    def parse_rating(val):
        if pd.isna(val) or val == "Invalid Rating":
            return None
        m = re.search(r"\d+(\.\d+)?", val)
        return float(m.group()) if m else None

    def parse_colors(val):
        if pd.isna(val):
            return 0
        m = re.search(r"\d+", val)
        return int(m.group()) if m else 0

    def clean_label(val, label):
        return str(val).replace(label, "").strip() if pd.notna(val) else ""

    df["Price"] = df["Price"].apply(parse_price)
    df["Rating"] = df["Rating"].apply(parse_rating)
    df["Colors"] = df["Colors"].apply(parse_colors)
    df["Size"] = df["Size"].apply(lambda x: clean_label(x, "Size: "))
    df["Gender"] = df["Gender"].apply(lambda x: clean_label(x, "Gender: "))

    df = df.dropna(subset=["Title", "Price", "Rating", "Size", "Gender"])
    df = df[~df["Title"].str.lower().eq("unknown product")]
    df = df.drop_duplicates()

    df = df.astype({
        "Price": float,
        "Rating": float,
        "Colors": int,
        "Size": str,
        "Gender": str
    })

    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"])

    return df.reset_index(drop=True)
