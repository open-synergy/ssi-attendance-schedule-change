# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

from odoo.addons.ssi_decorator import ssi_decorator


class AttendanceScheduleChange(models.Model):
    """
    Transactional document in which an employee asks to change the start
    and end time of attendance schedule slots on one of their own open
    timesheets. The new times are written to the slots when the document
    is done, and the previous times are kept on the detail lines.
    Follows the confirm, approve and done workflow.
    """

    _name = "attendance_schedule_change"
    _inherit = [
        "mixin.transaction_cancel",
        "mixin.transaction_done",
        "mixin.transaction_confirm",
        "mixin.many2one_configurator",
        "mixin.employee_document",
    ]
    _description = "Attendance Schedule Change"

    # Multiple Approval Attribute
    _approval_from_state = "draft"
    _approval_to_state = "done"
    _approval_state = "confirm"
    _after_approved_method = "action_done"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True
    _automatically_insert_done_policy_fields = False
    _automatically_insert_done_button = False
    _automatically_insert_open_policy_fields = False
    _automatically_insert_open_button = False

    _statusbar_visible_label = "draft,confirm,done"
    _policy_field_order = [
        "confirm_ok",
        "approve_ok",
        "reject_ok",
        "restart_approval_ok",
        "cancel_ok",
        "restart_ok",
        "done_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_confirm",
        "action_approve_approval",
        "action_reject_approval",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_confirm",
        "dom_reject",
        "dom_done",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "done"

    date = fields.Date(
        string="Date",
        required=True,
        readonly=True,
        default=fields.Date.context_today,
        states={"draft": [("readonly", False)]},
        help="Date of the schedule change request.",
    )
    type_id = fields.Many2one(
        string="Type",
        comodel_name="attendance_schedule_change_type",
        required=True,
        readonly=True,
        ondelete="restrict",
        states={"draft": [("readonly", False)]},
        help="Type of change that determines the available reasons.",
    )

    @api.depends("type_id")
    def _compute_allowed_reason_ids(self):
        """Restrict the selectable reasons to those allowed by ``type_id``.

        Uses the M2O Configurator helper with the selection method defined
        on the type: manual list, domain, or Python code.
        """
        for record in self:
            result = False
            if record.type_id:
                result = record._m2o_configurator_get_filter(
                    object_name="attendance_schedule_change_reason",
                    method_selection=record.type_id.reason_selection_method,
                    manual_recordset=record.type_id.reason_ids,
                    domain=record.type_id.reason_domain,
                    python_code=record.type_id.reason_python_code,
                )
            record.allowed_reason_ids = result

    allowed_reason_ids = fields.Many2many(
        string="Allowed Reasons",
        comodel_name="attendance_schedule_change_reason",
        compute="_compute_allowed_reason_ids",
        store=False,
        compute_sudo=True,
        help="Reasons available for the selected type, used as view domain.",
    )
    reason_id = fields.Many2one(
        string="Reason",
        comodel_name="attendance_schedule_change_reason",
        readonly=True,
        ondelete="restrict",
        states={"draft": [("readonly", False)]},
        help="Reason for this change, filtered by the selected type.",
    )

    @api.depends("employee_id")
    def _compute_allowed_timesheet_ids(self):
        """Restrict the selectable timesheets to open ones of the employee."""
        Timesheet = self.env["hr.timesheet"]
        for record in self:
            result = []
            if record.employee_id:
                criteria = [
                    ("employee_id", "=", record.employee_id.id),
                    ("state", "=", "open"),
                ]
                result = Timesheet.search(criteria).ids
            record.allowed_timesheet_ids = result

    allowed_timesheet_ids = fields.Many2many(
        string="Allowed Timesheets",
        comodel_name="hr.timesheet",
        compute="_compute_allowed_timesheet_ids",
        store=False,
        compute_sudo=True,
        help="Open timesheets of the employee, used as view domain.",
    )
    timesheet_id = fields.Many2one(
        string="# Timesheet",
        comodel_name="hr.timesheet",
        required=True,
        readonly=True,
        ondelete="restrict",
        states={"draft": [("readonly", False)]},
        help="Open timesheet whose schedule slots are being changed.",
    )
    detail_ids = fields.One2many(
        string="Details",
        comodel_name="attendance_schedule_change.detail",
        inverse_name="schedule_change_id",
        readonly=True,
        states={"draft": [("readonly", False)]},
        copy=True,
        help="Schedule slots to change, with their new start and end time.",
    )

    @api.model
    def _get_policy_field(self):
        res = super(AttendanceScheduleChange, self)._get_policy_field()
        policy_field = [
            "confirm_ok",
            "approve_ok",
            "done_ok",
            "cancel_ok",
            "reject_ok",
            "restart_ok",
            "restart_approval_ok",
            "manual_number_ok",
        ]
        res += policy_field
        return res

    @api.onchange("employee_id")
    def onchange_timesheet_id(self):
        self.timesheet_id = False

    @api.onchange("type_id")
    def onchange_reason_id(self):
        self.reason_id = False

    @api.constrains("employee_id", "timesheet_id")
    def _check_timesheet_owner(self):
        """Ensure the timesheet and its slots belong to the document.

        :raises ValidationError: when the timesheet belongs to another
            employee, or a line refers to a slot of another timesheet.
        """
        for record in self.sudo():
            if record.timesheet_id.employee_id != record.employee_id:
                raise ValidationError(
                    _(
                        """
Context: Change attendance schedule
Database ID: %s
Problem: Timesheet %s does not belong to employee %s
Solution: Choose a timesheet of the selected employee
"""
                    )
                    % (
                        record.id,
                        record.timesheet_id.display_name,
                        record.employee_id.display_name,
                    )
                )
            record.detail_ids._check_schedule_timesheet()

    @api.constrains("type_id", "reason_id")
    def _check_reason_allowed(self):
        """Ensure the reason is one of those allowed by the type.

        A document without a reason is accepted.

        :raises ValidationError: when ``reason_id`` is not one of
            ``allowed_reason_ids``.
        """
        for record in self.sudo():
            if not record.reason_id:
                continue
            if record.reason_id not in record.allowed_reason_ids:
                raise ValidationError(
                    _(
                        """
Context: Change attendance schedule
Database ID: %s
Problem: Reason %s is not allowed for type %s
Solution: Choose a reason allowed by the selected type
"""
                    )
                    % (
                        record.id,
                        record.reason_id.display_name,
                        record.type_id.display_name,
                    )
                )

    @ssi_decorator.pre_confirm_check()
    def _check_schedule_change_on_confirm(self):
        """Validate the detail lines before the document is confirmed.

        :raises UserError: see ``_check_schedule_change_detail()``
        """
        self.ensure_one()
        self._check_schedule_change_detail()

    @ssi_decorator.pre_done_check()
    def _check_schedule_change_on_done(self):
        """Validate the detail lines again before the slots are changed.

        :raises UserError: see ``_check_schedule_change_detail()`` and
            ``_check_schedule_unchanged()``
        """
        self.ensure_one()
        self._check_schedule_change_detail()
        self._check_schedule_unchanged()

    @ssi_decorator.post_done_action()
    def _apply_schedule_change(self):
        """Write the new start and end time to each schedule slot."""
        self.ensure_one()
        for detail in self.sudo().detail_ids:
            detail.schedule_id.write(
                {
                    "date_start": detail.date_start,
                    "date_end": detail.date_end,
                }
            )

    def _check_schedule_change_detail(self):
        """Ensure the document can still change its schedule slots.

        :raises UserError: when there is no detail line, the timesheet is
            not open, a slot has attendance or belongs to another
            timesheet, or a line does not change anything.
        """
        self.ensure_one()
        record = self.sudo()
        if not record.detail_ids:
            raise UserError(
                _(
                    """
Context: Change attendance schedule
Database ID: %s
Problem: The document has no detail line
Solution: Add at least one schedule slot to change
"""
                )
                % (record.id,)
            )
        if record.timesheet_id.state != "open":
            raise UserError(
                _(
                    """
Context: Change attendance schedule
Database ID: %s
Problem: Timesheet %s is not in progress
Solution: Use a timesheet that is in progress
"""
                )
                % (record.id, record.timesheet_id.display_name)
            )
        for detail in record.detail_ids:
            detail._check_detail_can_be_applied()

    def _check_schedule_unchanged(self):
        """Ensure no other process has changed the slots in the meantime.

        :raises UserError: when a slot no longer has the start and end
            time recorded on its detail line.
        """
        self.ensure_one()
        for detail in self.sudo().detail_ids:
            schedule = detail.schedule_id
            if (
                schedule.date_start != detail.old_date_start
                or schedule.date_end != detail.old_date_end
            ):
                raise UserError(
                    _(
                        """
Context: Change attendance schedule
Database ID: %s
Problem: Schedule slot %s was changed after it was added to this document
Solution: Cancel this document and create a new one
"""
                    )
                    % (self.id, schedule.id)
                )

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch
