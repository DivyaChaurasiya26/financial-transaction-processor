import pandas as pd

DOMESTIC_BRANDS = {
    "SWIGGY",
    "OLA",
    "IRCTC"
}


def detect_anomalies(df):

    df["is_anomaly"] = False
    df["anomaly_reason"] = ""

    medians = (
        df.groupby("account_id")["amount"]
        .median()
        .to_dict()
    )

    for index, row in df.iterrows():

        account_id = row["account_id"]

        median_amount = medians.get(
            account_id,
            0
        )

        # Rule 1: Amount > 3x account median
        if (
            median_amount > 0
            and row["amount"] > median_amount * 3
        ):
            df.at[index, "is_anomaly"] = True

            df.at[
                index,
                "anomaly_reason"
            ] = "Amount exceeds 3x account median"

        # Rule 2: Domestic merchant with USD currency
        merchant = str(
            row["merchant"]
        ).upper()

        currency = str(
            row["currency"]
        ).upper()

        if (
            currency == "USD"
            and merchant in DOMESTIC_BRANDS
        ):

            df.at[index, "is_anomaly"] = True

            if df.at[index, "anomaly_reason"]:
                df.at[
                    index,
                    "anomaly_reason"
                ] += "; "

            df.at[
                index,
                "anomaly_reason"
            ] += "Domestic merchant in USD"

    return df