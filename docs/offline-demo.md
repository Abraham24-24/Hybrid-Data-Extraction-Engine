# Offline Demonstration

Run the validation, deduplication, and export workflow without internet access using the synthetic fixtures in `examples/offline_records.json`.

All records in `examples/offline_records.json` are fictional and contain no third-party or sensitive data. They cover:

- Book records (`html_scraper` and `async_scraper`), including one duplicate across both sources to demonstrate source attribution.
- An API record (`api_scraper`) with `source_id`.
- A quote record (`selenium_scraper`) with `author`.
- One intentionally invalid book record (`price: null`) to demonstrate rejection statistics.

## Validate and export (standard library only)

From the repository root, run:

```bash
python - <<'EOF'
import csv
import json
from pathlib import Path

from utils.sqlite_store import save_to_sqlite
from validator import validate_records

raw_records = json.loads(
    Path("examples/offline_records.json").read_text(encoding="utf-8")
)
cleaned, stats = validate_records(raw_records)

print("Validation stats:", stats)

out_dir = Path("data/offline_demo")
out_dir.mkdir(parents=True, exist_ok=True)

# JSON export
(out_dir / "dataset.json").write_text(
    json.dumps(cleaned, ensure_ascii=False, indent=2),
    encoding="utf-8",
)

# CSV export
fieldnames = [
    "title",
    "price",
    "currency",
    "author",
    "source_id",
    "record_type",
    "sources",
]
with (out_dir / "dataset.csv").open("w", newline="", encoding="utf-8-sig") as handle:
    writer = csv.DictWriter(handle, fieldnames=fieldnames)
    writer.writeheader()
    for record in cleaned:
        writer.writerow({**record, "sources": "; ".join(record["sources"])})

# SQLite export
save_to_sqlite(cleaned, out_dir / "dataset.db")
EOF
```

Expected validation summary:

```text
Validation stats: {'input_records': 6, 'valid_records': 4, 'invalid_records': 1, 'duplicates_removed': 1}
Saved 4 records to SQLite: data/offline_demo/dataset.db
```

The overlapping book `"Field Guide to Offline Pipelines"` appears once with:

```json
"sources": ["html_scraper", "async_scraper"]
```

## Notes

- Outputs written under `data/` are ignored by `.gitignore`.
- The snippet above uses only the Python standard library alongside `validator.py` and `utils/sqlite_store.py`.
