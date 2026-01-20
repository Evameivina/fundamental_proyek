from utils.extract import scrape_all_pages
from utils.transform import clean_data
from utils.load import save_to_csv  

def main():
    try:
        print("Mulai proses ekstraksi data...")
        raw_df = scrape_all_pages(start=1, end=50)  
        print(f"Data mentah berhasil diambil: {len(raw_df)} baris")

        print("Mulai proses transformasi data...")
        clean_df = clean_data(raw_df)
        print(f"Data setelah transformasi: {len(clean_df)} baris")

        print("Mulai proses penyimpanan data ke CSV...")
        save_to_csv(clean_df, "products.csv")  

        print("ETL pipeline selesai dengan sukses!")
    except Exception as e:
        print(f"Terjadi kesalahan dalam ETL pipeline: {e}")

if __name__ == "__main__":
    main()
