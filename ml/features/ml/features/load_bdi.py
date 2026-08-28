"""Load raw BDI downloads and write one clean daily series."""

from pathlib import Path
import pandas as pd

RAW = Path("data/raw")
OUT = Path("data/processed/bdi_daily.csv")


def load_one(path: Path) -> pd.DataFrame:
    df = pd.read_csv(
        path,
        encoding="utf-8-sig",
        thousands=",",
        usecols=["Date", "Price"],
    )
    df["Date"] = pd.to_datetime(df["Date"], format="%m/%d/%Y")
    return df.rename(columns={"Date": "date", "Price": "bdi"})


def main() -> None:
    files = sorted(RAW.glob("bdi_*.csv"))
    if not files:
        raise SystemExit(f"no bdi_*.csv found in {RAW.resolve()}")

    df = pd.concat([load_one(f) for f in files], ignore_index=True)
    df = df.drop_duplicates(subset="date").sort_values("date").reset_index(drop=True)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)

    print(f"files read : {len(files)}")
    print(f"rows       : {len(df)}")
    print(f"range      : {df['date'].min().date()} to {df['date'].max().date()}")
    print(f"bdi min/max: {df['bdi'].min():.0f} / {df['bdi'].max():.0f}")
    print(f"written    : {OUT}")


if __name__ == "__main__":
    main()