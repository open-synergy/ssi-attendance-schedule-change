# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Attendance Schedule Change",
    "version": "14.0.1.0.4",
    "website": "https://simetri-sinergi.id",
    "author": "OpenSynergy Indonesia, PT. Simetri Sinergi Indonesia",
    "contributors": [
        "Andhitia Rama <andhitia.r@gmail.com>",
    ],
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": [
        "ssi_timesheet_attendance",
        "ssi_employee_document_mixin",
        "ssi_master_data_mixin",
        "ssi_transaction_confirm_mixin",
        "ssi_transaction_done_mixin",
        "ssi_transaction_cancel_mixin",
        "ssi_m2o_configurator_mixin",
        "web_tour",
    ],
    "data": [
        "security/ir_module_category/attendance_schedule_change.xml",
        "security/res_groups/attendance_schedule_change_type.xml",
        "security/res_groups/attendance_schedule_change_reason.xml",
        "security/res_groups/attendance_schedule_change.xml",
        "security/ir_model_access/attendance_schedule_change_type.xml",
        "security/ir_model_access/attendance_schedule_change_reason.xml",
        "security/ir_model_access/attendance_schedule_change.xml",
        "security/ir_rule/attendance_schedule_change.xml",
        "ir_sequence/attendance_schedule_change.xml",
        "sequence_template/attendance_schedule_change.xml",
        "approval_template/attendance_schedule_change.xml",
        "policy_template/attendance_schedule_change.xml",
        "menu.xml",
        "views/attendance_schedule_change_type_views.xml",
        "views/attendance_schedule_change_reason_views.xml",
        "views/attendance_schedule_change_views.xml",
        "views/assets.xml",
    ],
}
