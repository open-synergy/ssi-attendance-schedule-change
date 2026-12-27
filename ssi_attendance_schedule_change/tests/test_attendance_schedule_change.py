# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestAttendanceScheduleChange(YamlTransactionCase):
    """Cover the ``attendance_schedule_change`` workflow and its guards."""

    def test_attendance_schedule_change(self):
        """Run the workflow and negative scenarios."""
        self.run_yaml_scenario("test_data_attendance_schedule_change.yaml")
