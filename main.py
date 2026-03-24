from etl.extract import extract
from etl.transform import transform
from etl.load import load

if __name__ == "__main__":
    SERVER = r"FURY\SQLEXPRESS"
    DATABASE = "test"

    raw_df = extract("data/sales.csv")
    clean_df = transform(raw_df)
    load(clean_df, SERVER, DATABASE)