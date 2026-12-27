# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestAttendanceScheduleChangeType(YamlTransactionCase):
    """Cover the type and reason master data."""

    def test_attendance_schedule_change_type(self):
        """Run the master data scenarios."""
        self.run_yaml_scenario("test_data_attendance_schedule_change_type.yaml")
