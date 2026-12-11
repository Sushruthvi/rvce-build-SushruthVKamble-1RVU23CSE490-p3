from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta

from data_loader import Shipment, load_holidays, load_shipments

REPORT_DATE = date(2026, 12, 8)
END_OF_DAY = time(23, 59)

INVALID_PROMISED_BY_REASON = "promised_by is earlier than created_at"


@dataclass(frozen=True)
class HubMetrics:
    hub: str
    shipments_due: int
    delivered_on_time: int
    breached: int
    breach_pct: float


@dataclass(frozen=True)
class ExcludedShipment:
    shipment_id: str
    hub: str
    reason: str


@dataclass
class HubAccumulator:
    shipments_due: int = 0
    delivered_on_time: int = 0
    breached: int = 0


@dataclass(frozen=True)
class LateDeliveryReport:
    hubs: list[HubMetrics]
    excluded: list[ExcludedShipment]


def effective_promised_by(
    promised_by: datetime,
    hub: str,
    holidays: dict[str, set[date]],
) -> datetime:
    hub_holidays = holidays.get(hub, set())
    deadline_date = promised_by.date()

    while deadline_date in hub_holidays:
        deadline_date += timedelta(days=1)

    if deadline_date == promised_by.date():
        return promised_by

    return datetime.combine(deadline_date, END_OF_DAY)


def is_due(deadline: datetime, report_date: date) -> bool:
    return deadline.date() <= report_date


def is_on_time(delivered_at: datetime, deadline: datetime) -> bool:
    return delivered_at <= deadline


def classify_due_shipment(
    shipment: Shipment,
    deadline: datetime,
) -> str:
    if shipment.delivered_at is None:
        return "breached"
    if is_on_time(shipment.delivered_at, deadline):
        return "on_time"
    return "breached"


def build_hub_metrics(totals: dict[str, HubAccumulator]) -> list[HubMetrics]:
    metrics: list[HubMetrics] = []

    for hub, counts in totals.items():
        if counts.shipments_due == 0:
            breach_pct = 0.0
        else:
            breach_pct = round(
                (counts.breached / counts.shipments_due) * 100,
                1,
            )

        metrics.append(
            HubMetrics(
                hub=hub,
                shipments_due=counts.shipments_due,
                delivered_on_time=counts.delivered_on_time,
                breached=counts.breached,
                breach_pct=breach_pct,
            )
        )

    metrics.sort(key=lambda row: (-row.breach_pct, row.hub))
    return metrics


def build_report(
    shipments: list[Shipment] | None = None,
    holidays: dict[str, set[date]] | None = None,
    report_date: date = REPORT_DATE,
) -> LateDeliveryReport:
    if shipments is None:
        shipments = load_shipments()
    if holidays is None:
        holidays = load_holidays()

    totals: dict[str, HubAccumulator] = {}
    excluded: list[ExcludedShipment] = []

    for shipment in shipments:
        if shipment.promised_by < shipment.created_at:
            excluded.append(
                ExcludedShipment(
                    shipment_id=shipment.shipment_id,
                    hub=shipment.hub,
                    reason=INVALID_PROMISED_BY_REASON,
                )
            )
            continue

        deadline = effective_promised_by(
            shipment.promised_by,
            shipment.hub,
            holidays,
        )
        if not is_due(deadline, report_date):
            continue

        hub_totals = totals.setdefault(shipment.hub, HubAccumulator())
        hub_totals.shipments_due += 1

        outcome = classify_due_shipment(shipment, deadline)
        if outcome == "on_time":
            hub_totals.delivered_on_time += 1
        else:
            hub_totals.breached += 1

    return LateDeliveryReport(
        hubs=build_hub_metrics(totals),
        excluded=excluded,
    )
