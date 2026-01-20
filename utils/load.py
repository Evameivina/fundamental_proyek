import pandas as pd

def save_to_csv(df: pd.DataFrame, output_path: str) -> None:
    """
    Simpan DataFrame ke file CSV tanpa menyertakan index.

    Args:
        df (pd.DataFrame): DataFrame yang akan disimpan.
        output_path (str): Path file output CSV.

    Raises:
        Exception: Jika terjadi kegagalan saat menyimpan file CSV.
    """
    try:
        df.to_csv(output_path, index=False)
        print(f"CSV berhasil dibuat di: {output_path}")
    except Exception as e:
        print(f"Gagal menyimpan CSV: {e}")
        raise
