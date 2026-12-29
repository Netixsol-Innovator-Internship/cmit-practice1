from __future__ import annotations

import html
import re
from pathlib import Path
import pandas as pd


def parse_day_month_date(value: str, swap_day_month: bool = False) -> pd.Timestamp:
    """Parse slash-separated dates like DD/MM/YYYY (or MM/DD/YYYY if swapped)."""
    match = re.fullmatch(r"\s*(\d{1,2})/(\d{1,2})/(\d{4})\s*", str(value))
    if not match:
        raise ValueError(f"Unsupported date format: {value!r}")

    first, second, year = int(match.group(1)), int(match.group(2)), int(match.group(3))
    day, month = (second, first) if swap_day_month else (first, second)
    return pd.Timestamp(year=year, month=month, day=day)


def clean_text(text: object) -> str:
    """Decode HTML entities, normalize whitespace/newlines, redact @handles, and mask URLs."""
    if pd.isna(text):
        return ""
    value = html.unescape(str(text))
    value = re.sub(r"[\r\n\t]+", " ", value)
    value = re.sub(r" {2,}", " ", value)
    value = re.sub(r"@\w+", "@redacted", value)
    # Custom rule (Task 7): mask external URLs / t.co links
    value = re.sub(r"https?://\S+|t\.co/\S+", "[URL]", value)
    return value.strip()


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Clean sample.csv records into a deterministic, privacy-safe DataFrame."""
    cleaned = df.copy()

    cleaned["tweet_id"] = pd.to_numeric(cleaned["tweet_id"], errors="raise").astype("int64")
    cleaned = cleaned.drop_duplicates(subset=["tweet_id"], keep="first").copy()

    cleaned["inbound"] = cleaned["inbound"].astype(bool)
    cleaned["created_at_utc"] = pd.to_datetime(
        cleaned["created_at"], format="%a %b %d %H:%M:%S %z %Y", utc=True, errors="raise"
    ).dt.strftime("%Y-%m-%dT%H:%M:%SZ")

    cleaned["author_type"] = cleaned["author_id"].apply(
        lambda v: "brand" if pd.isna(pd.to_numeric(v, errors="coerce")) else "customer_redacted"
    )
    cleaned["author_id_clean"] = cleaned.apply(
        lambda r: str(r["author_id"]).strip() if r["author_type"] == "brand" else "REDACTED_USER",
        axis=1,
    )

    cleaned["text_clean"] = cleaned["text"].apply(clean_text)
    cleaned = cleaned[cleaned["text_clean"] != ""].copy()

    for col in ("response_tweet_id", "in_response_to_tweet_id"):
        if col in cleaned.columns:
            cleaned[col] = cleaned[col].astype("string").str.strip()

    output_cols = [
        "tweet_id",
        "author_type",
        "author_id_clean",
        "inbound",
        "created_at_utc",
        "text_clean",
        "response_tweet_id",
        "in_response_to_tweet_id",
    ]
    return cleaned[output_cols].reset_index(drop=True)


def main() -> None:
    input_path = Path("data/raw/sample.csv")
    if not input_path.exists() and Path("sample.csv").exists():
        input_path = Path("sample.csv")

    raw_df = pd.read_csv(input_path)
    cleaned_df = clean_dataframe(raw_df)
    cleaned_df.to_csv("clean.csv", index=False)
    print(f"Wrote clean.csv with {len(cleaned_df)} rows.")


if __name__ == "__main__":
    main()