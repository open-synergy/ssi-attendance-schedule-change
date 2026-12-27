# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase — NOT HttpCase. 14.0's HttpCase has no cls.env in
# setUpClass (see odoo-development-ui-test skill, structure-and-runner.md).
from datetime import timedelta

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiAttendanceScheduleChange(HttpSavepointCase):
    """Tour tests for the work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the fixtures of the tours.

        ``attendance_schedule_change_validator_group`` already grants
        ``base.user_admin`` membership by default (see
        ``security/res_groups/attendance_schedule_change.xml``) and implies
        both
        the user and viewer groups, so ``admin`` can run every tour here
        (including approving, since the shipped "Standard"
        ``approval.template`` draws its approvers from the same
        Validator group) without any extra group setup.

        Every fixture record's ``user_id`` is set explicitly to
        ``admin`` — ``cls.env`` runs as SUPERUSER here, and the record
        rule ``attendance_schedule_change_internal_user_rule`` would otherwise
        hide records owned by someone else from the ``admin`` tour
        session.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        cls.calendar = cls.env.ref("resource.resource_calendar_std")
        cls.change_type = cls.env["attendance_schedule_change_type"].create(
            {
                "name": "TOUR ASC Type",
                "code": "/",
                "reason_selection_method": "domain",
                "reason_domain": "[]",
            }
        )
        cls.change_reason = cls.env["attendance_schedule_change_reason"].create(
            {"name": "TOUR ASC Reason", "code": "/"}
        )

        # Used by the create tour: an employee with an open timesheet that
        # already has computed Attendance Schedules, so the
        # Attendance Schedule dropdown has slots to pick. The timesheet gets
        # an explicit manual document number (instead of the default "/")
        # so the create tour can pick it from the many2one dropdown by
        # typing a unique, stable string — relying on domain uniqueness
        # plus a blind click on the first autocomplete result is unsafe:
        # a race between the employee_id onchange (which recomputes
        # allowed_timesheet_ids) and opening the dropdown can leave the
        # search text/result stale, and an untargeted click can land on
        # the "Create ..." quick-create option instead of the real record.
        cls.employee_create = cls._create_employee("TOUR ASC Employee Create")
        cls.timesheet_create = cls._create_timesheet(
            cls.employee_create, "TOUR-ASC-TS-CREATE"
        )

        cls.employee_edit = cls._create_employee("TOUR ASC Employee Edit")
        cls.timesheet_edit = cls._create_timesheet(
            cls.employee_edit, "TOUR-ASC-TS-EDIT"
        )
        cls.rec_edit = cls._create_change(
            cls.employee_edit, cls.timesheet_edit, "TOUR-ASC-EDIT"
        )

        cls.employee_delete = cls._create_employee("TOUR ASC Employee Delete")
        cls.timesheet_delete = cls._create_timesheet(
            cls.employee_delete, "TOUR-ASC-TS-DELETE"
        )
        cls.rec_delete = cls._create_change(
            cls.employee_delete, cls.timesheet_delete, "TOUR-ASC-DELETE"
        )

        cls.employee_confirm = cls._create_employee("TOUR ASC Employee Confirm")
        cls.timesheet_confirm = cls._create_timesheet(
            cls.employee_confirm, "TOUR-ASC-TS-CONFIRM"
        )
        cls.rec_confirm = cls._create_change(
            cls.employee_confirm, cls.timesheet_confirm, "TOUR-ASC-CONFIRM"
        )

        cls.employee_approve = cls._create_employee("TOUR ASC Employee Approve")
        cls.timesheet_approve = cls._create_timesheet(
            cls.employee_approve, "TOUR-ASC-TS-APPROVE"
        )
        cls.rec_approve = cls._create_change(
            cls.employee_approve, cls.timesheet_approve, "TOUR-ASC-APPROVE"
        )
        cls.rec_approve.with_user(cls.admin).action_confirm()
        cls.rec_approve.invalidate_cache()

        cls.employee_reject = cls._create_employee("TOUR ASC Employee Reject")
        cls.timesheet_reject = cls._create_timesheet(
            cls.employee_reject, "TOUR-ASC-TS-REJECT"
        )
        cls.rec_reject = cls._create_change(
            cls.employee_reject, cls.timesheet_reject, "TOUR-ASC-REJECT"
        )
        cls.rec_reject.with_user(cls.admin).action_confirm()
        cls.rec_reject.invalidate_cache()

        cls.employee_cancel = cls._create_employee("TOUR ASC Employee Cancel")
        cls.timesheet_cancel = cls._create_timesheet(
            cls.employee_cancel, "TOUR-ASC-TS-CANCEL"
        )
        cls.rec_cancel = cls._create_change(
            cls.employee_cancel, cls.timesheet_cancel, "TOUR-ASC-CANCEL"
        )

        cls.cancel_reason = cls.env["base.cancel_reason"].create(
            {
                "name": "TOUR ASC Cancel Reason",
                "code": "TOURASC",
                "global_use": True,
            }
        )

        cls.employee_restart = cls._create_employee("TOUR ASC Employee Restart")
        cls.timesheet_restart = cls._create_timesheet(
            cls.employee_restart, "TOUR-ASC-TS-RESTART"
        )
        cls.rec_restart = cls._create_change(
            cls.employee_restart, cls.timesheet_restart, "TOUR-ASC-RESTART"
        )
        cls.rec_restart.with_user(cls.admin).with_context(
            bypass_policy_check=True
        ).action_cancel(cls.cancel_reason)
        cls.rec_restart.invalidate_cache()

    @classmethod
    def _create_employee(cls, name):
        """Create one ``hr.employee`` fixture used to identify a row.

        :param name: employee name, also used by the tours to locate the
            row in the list view (the Employee column is always visible)
        :return: the created ``hr.employee`` record
        :rtype: :class:`HrEmployee`
        """
        return cls.env["hr.employee"].create({"name": name})

    @classmethod
    def _create_timesheet(cls, employee, name):
        """Create, open, and compute schedules for one ``hr.timesheet``.

        :param employee: the ``hr.employee`` the timesheet belongs to
        :param name: manual document number, also used by the create tour
            to locate this record in the ``# Timesheet`` many2one dropdown
        :return: the created ``hr.timesheet`` record, in state Open, with
            its Attendance Schedules already computed from the calendar
        :rtype: :class:`HrTimesheet`
        """
        timesheet = cls.env["hr.timesheet"].create(
            {
                "name": name,
                "employee_id": employee.id,
                "date_start": "2026-01-01",
                "date_end": "2026-01-31",
                "working_schedule_id": cls.calendar.id,
                "user_id": cls.admin.id,
            }
        )
        timesheet.with_user(cls.admin).with_context(
            bypass_policy_check=True
        ).action_open()
        timesheet.invalidate_cache()
        timesheet.with_user(cls.admin).with_context(
            bypass_policy_check=True
        ).action_compute_schedule()
        timesheet.invalidate_cache()
        return timesheet

    @classmethod
    def _create_change(cls, employee, timesheet, tag):
        """Create one draft ``attendance_schedule_change`` with one line.

        :param employee: the ``hr.employee`` the document belongs to
        :param timesheet: the employee's open ``hr.timesheet``
        :param tag: unused directly here, the caller identifies the row
            in the list view via ``employee.name`` instead
        :return: the created record
        :rtype: :class:`AttendanceScheduleChange`
        """
        slot = cls.env["hr.timesheet_attendance_schedule"].search(
            [("sheet_id", "=", timesheet.id)], order="date_start", limit=1
        )
        return cls.env["attendance_schedule_change"].create(
            {
                "employee_id": employee.id,
                "type_id": cls.change_type.id,
                "reason_id": cls.change_reason.id,
                "timesheet_id": timesheet.id,
                "date": "2026-01-15",
                "user_id": cls.admin.id,
                "detail_ids": [
                    (
                        0,
                        0,
                        {
                            "schedule_id": slot.id,
                            "date_start": slot.date_start + timedelta(minutes=30),
                            "date_end": slot.date_end,
                        },
                    )
                ],
            }
        )

    def test_create(self):
        """Run the create tour.

        IK: docs/attendance_schedule_change/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour.

        IK: docs/attendance_schedule_change/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour.

        IK: docs/attendance_schedule_change/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_delete",
            login="admin",
        )

    def test_confirm(self):
        """Run the confirm tour.

        IK: docs/attendance_schedule_change/04-confirm.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_confirm",
            login="admin",
        )

    def test_approve(self):
        """Run the approve tour.

        IK: docs/attendance_schedule_change/05-approve.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_approve",
            login="admin",
        )

    def test_reject(self):
        """Run the reject tour.

        IK: docs/attendance_schedule_change/06-reject.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_reject",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour.

        IK: docs/attendance_schedule_change/10-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_cancel",
            login="admin",
        )

    def test_restart(self):
        """Run the restart tour.

        IK: docs/attendance_schedule_change/12-restart.md
        """
        self.start_tour(
            "/web",
            "ssi_attendance_schedule_change_attendance_schedule_change_restart",
            login="admin",
        )
