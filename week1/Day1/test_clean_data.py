import pandas as pd
from clean_data import clean_dataframe, clean_text, parse_day_month_date


def test_clean_dataframe_removes_raw_mentions_and_entities():
    raw = pd.DataFrame(
        [
            {
                "tweet_id": 1,
                "author_id": "105834",
                "inbound": True,
                "created_at": "Wed Oct 11 06:55:44 +0000 2017",
                "text": "@AppleSupport help &amp;   info\nplease",
                "response_tweet_id": None,
                "in_response_to_tweet_id": None,
            }
        ]
    )
    cleaned = clean_dataframe(raw)
    assert len(cleaned) == 1
    assert cleaned.loc[0, "text_clean"] == "@redacted help & info please"
    assert cleaned.loc[0, "author_id_clean"] == "REDACTED_USER"
    assert cleaned.loc[0, "created_at_utc"] == "2017-10-11T06:55:44Z"


def test_deduplicates_by_tweet_id():
    row = {
        "tweet_id": 42,
        "author_id": "AppleSupport",
        "inbound": False,
        "created_at": "Wed Oct 11 13:25:49 +0000 2017",
        "text": "We can help.",
        "response_tweet_id": "43",
        "in_response_to_tweet_id": None,
    }
    cleaned = clean_dataframe(pd.DataFrame([row, row]))
    assert len(cleaned) == 1
    assert cleaned.loc[0, "author_type"] == "brand"
    assert cleaned.loc[0, "author_id_clean"] == "AppleSupport"


def test_clean_text_handles_empty_and_newlines():
    assert clean_text(None) == ""
    assert clean_text("line1\r\n\tline2") == "line1 line2"


def test_parse_day_month_date_standard():
    dt = parse_day_month_date("04/03/2026", swap_day_month=False)
    assert dt == pd.Timestamp("2026-03-04")


def test_swap_day_month_is_caught():
    expected = pd.Timestamp("2026-03-04")
    standard = parse_day_month_date("04/03/2026", swap_day_month=False)
    swapped = parse_day_month_date("04/03/2026", swap_day_month=True)

    assert standard == expected
    assert swapped != expected
    assert swapped == pd.Timestamp("2026-04-03")


def test_custom_rule_masks_urls():
    raw = "Reply in DM: https://t.co/GDrqU22YpT or visit http://example.com/help"
    assert clean_text(raw) == "Reply in DM: [URL] or visit [URL]"