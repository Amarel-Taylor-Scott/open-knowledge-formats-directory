# Contributing

This is a curated directory of public **open knowledge & data formats /
specifications**. Listings are pointers to official specs/sites (name, steward,
category, status) — no third-party content is vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Format(...)` with the correct category, the
   maintaining `steward`, the `open` flag, a `status` (standard body or license),
   a short note, and the official spec/site URL. List only **open, publicly
   documented** formats; omit anything you can't verify.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the official specification.

## Quality bar

- Every entry must link the official spec/site and name the correct steward
  (W3C, IETF, Apache, etc.).
- Keep the focus on formats relevant to representing/exchanging knowledge & data
  for AI. No proprietary/closed formats.
- `python main.py generate` must leave `README.md` unchanged in CI.
