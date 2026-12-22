# posting-notifier

Edit `WATCHLIST` in [`companies.py`](companies.py) to change which companies
trigger notifications or add alternate names. Matching ignores case, spacing,
punctuation, emoji, and common legal suffixes. Aliases such as `SIG` and
`Susquehanna International Group (SIG)` share the same cross-repo cooldown.
Adding a company won't send alerts for postings the poller has already seen.
