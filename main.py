from scripts.etl import extract, transform, load
import logging
logging.basicConfig(level=logging.INFO)

def main():
    raw_path = "data/raw/sales.csv"
    processed_path = "data/processed/cleaned_sales.csv"

    df = extract(raw_path)
    df = transform(df)
    load(df, processed_path)

    logging.info("ETL completed successfully.")

if __name__ == "__main__":
    main()