sample.csv used for Day 1; twcs.csv also has masked redaction tokens like ### seen in full-dataset previews

Task 4: Fault Inventory for sample.csv
Mixed-type / inconsistent author_id: Combines numeric user IDs with 13 brand handles (ChaseSupport, VirginTrains, AppleSupport, SpotifyCares, British_Airways, O2, comcastcares, sprintcare, SouthwestAir, Ask_Spectrum, Tesco, HPSupport, UPSHelp), breaking uniform ID typing.

Non-atomic response_tweet_id values: 7 non-null rows contain comma-separated lists of tweet IDs instead of one atomic ID per record.

Missing / sparse relational IDs: 28 missing values in response_tweet_id and 25 missing values in in_response_to_tweet_id (expected for thread roots/leaves, but must be typed consistently as nullable integers, not floats/strings).

Timestamp string formatting: created_at uses Twitter text format (Wed Oct 11 06:55:44 +0000 2017) rather than a normalized ISO-8601 UTC timestamp.

HTML entities in text: 8 rows contain encoded entities (such as &amp;) that should be unescaped.

Embedded line breaks / control whitespace: 2 rows contain newlines or tabs inside text.

Repeated internal spaces: 6 rows contain runs of 2+ spaces inside text.

Privacy / PII exposure (@mentions): 92 of 93 rows contain @ mentions in text (mixing customer handles/IDs and brand handles), creating privacy/leakage risk if exported raw.

External URLs / tracking links: 26 rows contain URLs or t.co links that may need normalization or policy review.

Numeric ID precision / float coercion risk: Nullable ID columns (response_tweet_id, in_response_to_tweet_id) risk turning into .0 floats in pandas/CSV round-trips if not explicitly cast to nullable Int64 or string IDs.