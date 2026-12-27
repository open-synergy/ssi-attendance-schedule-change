# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class AttendanceScheduleChangeType(models.Model):
    """
    Master data for types of attendance schedule change.
    Each type controls which reasons are available for selection via the
    M2O Configurator pattern (manual list, domain, or Python code).
    """

    _name = "attendance_schedule_change_type"
    _inherit = ["mixin.master_data"]
    _description = "Attendance Schedule Change Type"

    # M2O Configurator for reason_id
    reason_selection_method = fields.Selection(
        string="Reason Selection Method",
        default="domain",
        selection=[
            ("manual", "Manual"),
            ("domain", "Domain"),
            ("code", "Python Code"),
        ],
        required=True,
        help=(
            "Method used to filter the reasons available for this type. "
            "Manual: pick from a fixed list. "
            "Domain: filter with an Odoo domain expression. "
            "Python Code: compute programmatically."
        ),
    )
    reason_ids = fields.Many2many(
        string="Reasons",
        comodel_name="attendance_schedule_change_reason",
        relation="rel_schedule_change_type_2_reason",
        column1="type_id",
        column2="reason_id",
        help="Allowed reasons when the selection method is Manual.",
    )
    reason_domain = fields.Text(
        string="Reason Domain",
        default="[]",
        help=(
            "Odoo domain expression used to filter the allowed reasons "
            "when the selection method is Domain."
        ),
    )
    reason_python_code = fields.Text(
        string="Reason Python Code",
        default="result = []",
        help=(
            "Python code returning a list of reason IDs when the selection "
            "method is Python Code."
        ),
    )
