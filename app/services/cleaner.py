import pandas as pd


def parse_date(date_value):

    try:
        return pd.to_datetime(
            date_value,
            dayfirst=True
        )

    except:
        return None


def clean_transactions(file_path):

    df = pd.read_csv(file_path)

    raw_count = len(df)

    df["date"] = (
        df["date"]
        .apply(parse_date)
    )
    df["amount"] = (
    df["amount"]
    .astype(str)
    .str.replace("$", "", regex=False)
)

    df["amount"] = pd.to_numeric(
    df["amount"],
    errors="coerce"
)
    df["currency"] = (
    df["currency"]
    .astype(str)
    .str.upper()
)
    df["status"] = (
    df["status"]
    .astype(str)
    .str.upper()
)
    df["category"] = (
    df["category"]
    .fillna("Uncategorised")
)
    df = df.drop_duplicates()
    clean_count = len(df)
    clean_file_path = (
    file_path.replace(
        ".csv",
        "_clean.csv"
    )
)

    df.to_csv(
    clean_file_path,
    index=False
)
    return (
    df,
    raw_count,
    clean_count
)