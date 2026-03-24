import pandas as pd

def transform(df):
    # Drop rows with missing customer names
    df = df.dropna(subset=["customer"])
    print(f"[Transform] After dropping nulls: {len(df)} rows")

    # Remove duplicate orders
    df = df.drop_duplicates(subset=["order_id"])
    print(f"[Transform] After removing duplicates: {len(df)} rows")

    # Parse dates, drop rows with invalid dates
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])
    print(f"[Transform] After fixing dates: {len(df)} rows")

    # Remove orders with zero or negative quantity
    df = df[df["quantity"] > 0]
    print(f"[Transform] After filtering bad quantities: {len(df)} rows")

    # Add a calculated column: total sale value
    df["total_sale"] = df["quantity"] * df["unit_price"]

    print(f"[Transform] Final clean dataset: {len(df)} rows")
    return df