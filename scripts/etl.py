import pandas as pd


# =========================
# 1️⃣ EXTRACT
# =========================
def extract(path):
    df = pd.read_csv(path)
    return df


# =========================
# 2️⃣ TRANSFORM
# =========================

def segment_hour(hour):
    if hour < 9:
        return "Early"
    elif 9 <= hour <= 16:
        return "Peak"
    else:
        return "Evening"


def data_quality_report(df):
    print("----- DATA QUALITY REPORT -----")
    print("Rows:", len(df))
    print("Duplicates:", df.duplicated().sum())
    print("Missing values:\n", df.isnull().sum())
    print("Negative money:", (df["money"] < 0).sum())
    print("--------------------------------")


def transform(df):

    # Convert datetime
    df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")

    # Remove invalid datetime
    df = df.dropna(subset=["datetime"])

    # Remove invalid money
    df = df[df["money"] > 0]

    # Remove duplicates
    df = df.drop_duplicates()

    # Create time features
    df["month"] = df["datetime"].dt.month
    df["hour"] = df["datetime"].dt.hour

    # Create business segment
    df["segment"] = df["hour"].apply(segment_hour)

    invalid_card_rows = df[(df["cash_type"] == "card") & (df["card"].isnull())]
    if not invalid_card_rows.empty:
        raise ValueError("Found card payments without card ID. Stopping pipeline.")
    # Run data quality report
    data_quality_report(df)

    return df


# =========================
# 3️⃣ LOAD
# =========================
def load(df, output_path):
    df.to_csv(output_path, index=False)