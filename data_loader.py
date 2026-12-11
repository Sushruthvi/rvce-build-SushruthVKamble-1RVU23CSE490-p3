from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
SHIPMENTS_FILE = REPO_ROOT / "p3_shipments.csv"
HOLIDAYS_FILE = REPO_ROOT / "p3_holidays.txt"

TIMESTAMP_FORMATS = (
    "%Y-%m-%d %H:%M",
    "%d/%m/%Y %H:%M",
)


@dataclass(frozen=True)
class Shipment:
    shipment_id: str
    hub: str
    created_at: datetime
    promised_by: datetime
    delivered_at: datetime | None


def parse_timestamp(value: str) -> datetime:
    text = value.strip()
    for fmt in TIMESTAMP_FORMATS:
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    raise ValueError(f"Unrecognized timestamp format: {value!r}")


def parse_optional_timestamp(value: str | None) -> datetime | None:
    if value is None or not value.strip():
        return None
    return parse_timestamp(value)


def load_shipments(path: Path | None = None) -> list[Shipment]:
    shipments_path = path or SHIPMENTS_FILE
    shipments: list[Shipment] = []

    with shipments_path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            shipments.append(
                Shipment(
                    shipment_id=row["shipment_id"].strip(),
                    hub=row["hub"].strip(),
                    created_at=parse_timestamp(row["created_at"]),
                    promised_by=parse_timestamp(row["promised_by"]),
                    delivered_at=parse_optional_timestamp(row.get("delivered_at")),
                )
            )

    return shipments


def load_holidays(path: Path | None = None) -> dict[str, set[date]]:
    holidays_path = path or HOLIDAYS_FILE
    holidays: dict[str, set[date]] = {}

    with holidays_path.open(encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue

            hub, holiday_text = line.split()
            holidays.setdefault(hub, set()).add(date.fromisoformat(holiday_text))

    return holidays
