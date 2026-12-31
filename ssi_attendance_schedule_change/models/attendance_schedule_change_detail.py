# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError
from odoo.tools import format_datetime


class AttendanceScheduleChangeDetail(models.Model):
    """
    Detail line of an attendance schedule change document.
    Holds one schedule slot with its previous and its new start and end
    time.
    """

    _name = "attendance_schedule_change.detail"
    _description = "Attendance Schedule Change - Detail"
    _order = "schedule_change_id, old_date_start, id"

    schedule_change_id = fields.Many2one(
        string="# Attendance Schedule Change",
        comodel_name="attendance_schedule_change",
        required=True,
        ondelete="cascade",
        help="Schedule change document that owns this line.",
    )
    schedule_id = fields.Many2one(
        string="Attendance Schedule",
        comodel_name="hr.timesheet_attendance_schedule",
        required=True,
        ondelete="restrict",
        help="Schedule slot to change.",
    )
    old_date_start = fields.Datetime(
        string="Old Date Start",
        readonly=True,
        help="Start time of the slot before the change.",
    )
    old_date_end = fields.Datetime(
        string="Old Date End",
        readonly=True,
        help="End time of the slot before the change.",
    )
    date_start = fields.Datetime(
        string="New Date Start",
        required=True,
        help="New start time of the slot.",
    )
    date_end = fields.Datetime(
        string="New Date End",
        required=True,
        help="New end time of the slot.",
    )

    def name_get(self):
        """Name each line by its document and slot time.

        :return: list of ``(id, name)``
        :rtype: list
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.schedule_change_id.display_name,
                format_datetime(self.env, record.old_date_start),
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name="", args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search lines by the number of their document.

        :param name: text typed by the user
        :param args: additional search domain
        :param operator: comparison operator
        :param limit: maximum number of records
        :param name_get_uid: user used to read the names
        :return: IDs of the matching lines
        """
        domain = list(args or [])
        if name:
            domain.append(("schedule_change_id.name", operator, name))
        return self._search(domain, limit=limit, access_rights_uid=name_get_uid)

    @api.onchange("schedule_id")
    def onchange_old_date_start(self):
        self.old_date_start = self.schedule_id.date_start

    @api.onchange("schedule_id")
    def onchange_old_date_end(self):
        self.old_date_end = self.schedule_id.date_end

    @api.model_create_multi
    def create(self, vals_list):
        """Copy the slot time onto each new line.

        :param vals_list: list of values of the lines to create
        :return: the created lines
        :raises UserError: see ``_check_document_draft()``
        """
        for vals in vals_list:
            if vals.get("schedule_id"):
                vals.update(self._prepare_old_date_data(vals["schedule_id"]))
        records = super().create(vals_list)
        records._check_document_draft()
        return records

    def write(self, vals):
        """Refresh the slot time when the slot of a draft line changes.

        The lines can only be changed while their document is draft, and
        a line cannot be moved into a document that is not draft.

        :param vals: values to write
        :return: ``True``
        :raises UserError: see ``_check_document_draft()``
        """
        self._check_document_draft()
        result = super().write(vals)
        if vals.get("schedule_change_id"):
            self._check_document_draft()
        if vals.get("schedule_id"):
            drafts = self.filtered(lambda r: r.schedule_change_id.state == "draft")
            if drafts:
                super(AttendanceScheduleChangeDetail, drafts).write(
                    self._prepare_old_date_data(vals["schedule_id"])
                )
        return result

    def unlink(self):
        """Delete lines of draft documents only.

        :return: ``True``
        :raises UserError: see ``_check_document_draft()``
        """
        self._check_document_draft()
        return super().unlink()

    def _check_document_draft(self):
        """Ensure the document of each line is still draft.

        :raises UserError: when the document of a line is not draft.
        """
        for record in self:
            document = record.sudo().schedule_change_id
            if document.state != "draft":
                raise UserError(
                    _(
                        """
Context: Change attendance schedule
Database ID: %s
Problem: Document %s is not in draft; its lines cannot be changed
Solution: Restart the document to draft first
"""
                    )
                    % (document.id, document.display_name)
                )

    def _prepare_old_date_data(self, schedule_id):
        """Read the current time of a schedule slot.

        :param schedule_id: ID of the schedule slot
        :return: values for ``old_date_start`` and ``old_date_end``
        :rtype: dict
        """
        schedule = (
            self.env["hr.timesheet_attendance_schedule"].sudo().browse(schedule_id)
        )
        return {
            "old_date_start": schedule.date_start,
            "old_date_end": schedule.date_end,
        }

    def _check_detail_can_be_applied(self):
        """Ensure this line can be applied to its schedule slot.

        :raises UserError: when the slot has attendance, belongs to
            another timesheet, or the line changes nothing.
        """
        self.ensure_one()
        schedule = self.schedule_id
        document = self.schedule_change_id
        if schedule.state == "present":
            raise UserError(
                _(
                    """
Context: Change attendance schedule
Database ID: %s
Problem: Schedule slot %s already has attendance
Solution: Remove the line of this slot
"""
                )
                % (document.id, schedule.id)
            )
        if schedule.sheet_id != document.timesheet_id:
            raise UserError(
                _(
                    """
Context: Change attendance schedule
Database ID: %s
Problem: Schedule slot %s does not belong to timesheet %s
Solution: Choose a slot of the selected timesheet
"""
                )
                % (document.id, schedule.id, document.timesheet_id.display_name)
            )
        if (
            self.date_start == self.old_date_start
            and self.date_end == self.old_date_end
        ):
            raise UserError(
                _(
                    """
Context: Change attendance schedule
Database ID: %s
Problem: The line of schedule slot %s does not change anything
Solution: Set a new start or end time, or remove the line
"""
                )
                % (document.id, schedule.id)
            )

    @api.constrains("schedule_id", "schedule_change_id")
    def _check_schedule_timesheet(self):
        """Ensure the slot belongs to the timesheet of the document.

        :raises ValidationError: when the slot is on another timesheet.
        """
        for record in self.sudo():
            document = record.schedule_change_id
            schedule = record.schedule_id
            if schedule.sheet_id != document.timesheet_id:
                raise ValidationError(
                    _(
                        """
Context: Change attendance schedule
Database ID: %s
Problem: Schedule slot %s does not belong to timesheet %s
Solution: Choose a slot of the selected timesheet
"""
                    )
                    % (document.id, schedule.id, document.timesheet_id.display_name)
                )

    @api.constrains("date_start", "date_end")
    def _check_date_range(self):
        """Ensure the new end time is after the new start time.

        :raises ValidationError: when ``date_end`` is not after
            ``date_start``.
        """
        for record in self:
            if record.date_end <= record.date_start:
                raise ValidationError(
                    _(
                        """
Context: Change attendance schedule
Database ID: %s
Problem: New end time is not after the new start time
Solution: Set an end time later than the start time
"""
                    )
                    % (record.id,)
                )

    @api.constrains("schedule_id", "schedule_change_id")
    def _check_unique_schedule(self):
        """Ensure a schedule slot appears only once in a document.

        :raises ValidationError: when another line of the same document
            refers to the same slot.
        """
        for record in self:
            duplicates = self.search_count(
                [
                    ("schedule_change_id", "=", record.schedule_change_id.id),
                    ("schedule_id", "=", record.schedule_id.id),
                    ("id", "!=", record.id),
                ]
            )
            if duplicates:
                raise ValidationError(
                    _(
                        """
Context: Change attendance schedule
Database ID: %s
Problem: Schedule slot %s is listed more than once
Solution: Keep only one line for each slot
"""
                    )
                    % (record.schedule_change_id.id, record.schedule_id.id)
                )
