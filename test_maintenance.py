import unittest
from datetime import date
from maintenance_domain import MaintenanceAsset, WorkOrderStatus, transition_status


class TestMaintenanceDomain(unittest.TestCase):
    def test_due_date_and_overdue(self):
        asset = MaintenanceAsset("GEN-01", interval_days=90, last_service_date=date(2026, 9, 1))
        self.assertEqual(asset.next_due_date(), date(2026, 11, 30))
        self.assertTrue(asset.is_overdue(date(2026, 12, 1)))
        self.assertFalse(asset.is_overdue(date(2026, 11, 29)))

    def test_status_transitions(self):
        nxt = transition_status(WorkOrderStatus.OPEN, WorkOrderStatus.IN_PROGRESS)
        self.assertEqual(nxt, WorkOrderStatus.IN_PROGRESS)
        with self.assertRaises(ValueError):
            transition_status(WorkOrderStatus.OPEN, WorkOrderStatus.COMPLETED)


if __name__ == "__main__":
    unittest.main()
