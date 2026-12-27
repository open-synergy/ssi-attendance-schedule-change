# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase — NOT HttpCase. 14.0's HttpCase has no cls.env in
# setUpClass (see odoo-development-ui-test skill, structure-and-runner.md).
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiAttendanceScheduleChangeType(HttpSavepointCase):
    """Tour tests for the work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the fixtures of the tours.

        ``attendance_schedule_change_type_group`` already grants ``base.user_root``
        and ``base.user_admin`` membership by default (see
        ``security/res_groups/attendance_schedule_change_type.xml``), so ``admin``
        can run every tour here without any extra group setup.
        """
        super().setUpClass()
        cls.rec_edit = cls.env["attendance_schedule_change_type"].create(
            {"name": "TOUR ASCT Edit", "code": "/"}
        )
        cls.rec_delete = cls.env["attendance_schedule_change_type"].create(
            {"name": "TOUR ASCT Delete", "code": "/"}
        )
        cls.rec_deactivate = cls.env["attendance_schedule_change_type"].create(
            {"name": "TOUR ASCT Deactivate", "code": "/"}
        )
        cls.rec_activate = cls.env["attendance_schedule_change_type"].create(
            {"name": "TOUR ASCT Activate", "code": "/", "active": False}
        )

    def test_create(self):
        """Run the create tour.

        IK: docs/attendance_schedule_change_type/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_type_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour.

        IK: docs/attendance_schedule_change_type/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_type_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour.

        IK: docs/attendance_schedule_change_type/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_type_delete",
            login="admin",
        )

    def test_deactivate(self):
        """Run the deactivate tour.

        IK: docs/attendance_schedule_change_type/04-deactivate.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_type_deactivate",
            login="admin",
        )

    def test_activate(self):
        """Run the activate tour.

        IK: docs/attendance_schedule_change_type/05-activate.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_type_activate",
            login="admin",
        )
