from datetime import datetime
import unittest

from data_loader import load_holidays, load_shipments
from report_service import (
    INVALID_PROMISED_BY_REASON,
    build_report,
    classify_due_shipment,
    effective_promised_by,
)


class LateDeliveryReportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.shipments = load_shipments()
        cls.by_id = {s.shipment_id: s for s in cls.shipments}
        cls.holidays = load_holidays()
        cls.report = build_report(cls.shipments, cls.holidays)

    def shipment_status(self, shipment_id: str) -> str:
        shipment = self.by_id[shipment_id]
        deadline = effective_promised_by(
            shipment.promised_by,
            shipment.hub,
            self.holidays,
        )
        return classify_due_shipment(shipment, deadline)

    def test_exact_boundary_is_on_time(self) -> None:
        self.assertEqual(self.shipment_status("SF4100"), "on_time")

    def test_dd_mm_yyyy_timestamp_is_parsed_and_on_time(self) -> None:
        shipment = self.by_id["SF4101"]
        self.assertEqual(shipment.delivered_at, datetime(2026, 12, 4, 18, 30))
        self.assertEqual(self.shipment_status("SF4101"), "on_time")

    def test_holiday_deadline_shift(self) -> None:
        sf4102 = self.by_id["SF4102"]
        self.assertEqual(
            effective_promised_by(sf4102.promised_by, sf4102.hub, self.holidays),
            datetime(2026, 12, 7, 23, 59),
        )
        self.assertEqual(self.shipment_status("SF4102"), "on_time")
        self.assertEqual(self.shipment_status("SF4020"), "breached")

    def test_invalid_promised_by_is_excluded(self) -> None:
        self.assertEqual(len(self.report.excluded), 1)
        excluded = self.report.excluded[0]
        self.assertEqual(excluded.shipment_id, "SF4103")
        self.assertEqual(excluded.hub, "BLR-KORA")
        self.assertEqual(excluded.reason, INVALID_PROMISED_BY_REASON)

    def test_holiday_deliveries_keep_original_timestamps(self) -> None:
        self.assertEqual(self.shipment_status("SF4009"), "on_time")
        self.assertEqual(self.shipment_status("SF4010"), "breached")

    def test_undelivered_past_due_rows_are_breached(self) -> None:
        undelivered_ids = [
            "SF4001",
            "SF4004",
            "SF4005",
            "SF4006",
            "SF4007",
            "SF4008",
            "SF4012",
            "SF4015",
            "SF4017",
            "SF4024",
            "SF4025",
            "SF4026",
            "SF4028",
        ]
        for shipment_id in undelivered_ids:
            self.assertIsNone(self.by_id[shipment_id].delivered_at)
            self.assertEqual(self.shipment_status(shipment_id), "breached")

    def test_hub_totals_and_breach_pct_sort_order(self) -> None:
        expected = [
            ("PNQ-HADP", 10, 2, 8, 80.0),
            ("BLR-WHFD", 12, 4, 8, 66.7),
            ("BLR-KORA", 11, 5, 6, 54.5),
        ]
        actual = [
            (h.hub, h.shipments_due, h.delivered_on_time, h.breached, h.breach_pct)
            for h in self.report.hubs
        ]
        self.assertEqual(actual, expected)
        breach_pcts = [h.breach_pct for h in self.report.hubs]
        self.assertEqual(breach_pcts, sorted(breach_pcts, reverse=True))


if __name__ == "__main__":
    unittest.main()
