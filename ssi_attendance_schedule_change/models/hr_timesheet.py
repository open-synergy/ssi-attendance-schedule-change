# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, models


class HrTimesheet(models.Model):
    # Extension of hr.timesheet: reports the schedule change documents that
    # refer to the schedule slots of the timesheet, so that rebuilding the
    # schedules is refused before any slot is deleted.
    _inherit = "hr.timesheet"

    def _get_schedule_rebuild_blockers(self):
        """Add the schedule changes that refer to the schedule slots.

        Every document owning a detail line that points to a slot of this
        timesheet blocks the rebuild, whatever its state, because the
        database foreign key is ``restrict`` regardless of the state.

        :return: the blockers, each as ``(label, recordset)``
        :rtype: list
        """
        self.ensure_one()
        result = super(HrTimesheet, self)._get_schedule_rebuild_blockers()
        # sudo: the record rules of the lines must not hide a document
        # whose slots the rebuild would delete.
        details = (
            self.env["attendance_schedule_change.detail"]
            .sudo()
            .search([("schedule_id", "in", self.schedule_ids.ids)])
        )
        documents = details.mapped("schedule_change_id")
        if documents:
            result.append((_("Attendance Schedule Change"), documents))
        return result
