# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class AttendanceScheduleChangeReason(models.Model):
    """
    Master data for reasons used to justify an attendance schedule change.
    Categorizes why an employee asks to move the start or end time of a
    scheduled attendance slot.
    """

    _name = "attendance_schedule_change_reason"
    _inherit = ["mixin.master_data"]
    _description = "Attendance Schedule Change Reason"
