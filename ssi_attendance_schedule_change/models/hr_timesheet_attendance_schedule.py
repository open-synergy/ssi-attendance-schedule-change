# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models
from odoo.tools import format_datetime


class HrTimesheetAttendanceSchedule(models.Model):
    # Extension of hr.timesheet_attendance_schedule: the base model is
    # named by its database ID, which an employee cannot recognise. Views
    # that pass the ``show_schedule_datetime`` context show the slot time.
    _inherit = "hr.timesheet_attendance_schedule"

    def name_get(self):
        """Name each slot by its time when the context asks for it.

        :return: list of ``(id, name)``
        :rtype: list
        """
        if not self.env.context.get("show_schedule_datetime"):
            return super().name_get()
        result = []
        for record in self:
            name = "%s - %s" % (
                format_datetime(self.env, record.date_start),
                format_datetime(self.env, record.date_end),
            )
            result.append((record.id, name))
        return result
