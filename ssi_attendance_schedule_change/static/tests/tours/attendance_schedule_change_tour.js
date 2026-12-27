odoo.define("ssi_attendance_schedule_change.attendance_schedule_change_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // Flow 1 of every IK in this file: "Open the Human Resource > Timesheets
    // > Attendance Schedule Change menu." "Timesheets" is a level-2 menu with
    // children, so it renders as a dropdown-toggle section; "Attendance
    // Schedule Change" is a leaf underneath it (patterns.md "Jumlah level menu di
    // IK != jumlah step tour"). The breadcrumb gate checks the ACTION
    // title ("Attendance Schedule Change" — see views/attendance_schedule_change_views.xml),
    // not the menu label.
    var openAttendanceScheduleChangeList = function () {
        return [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the Human Resource app",
                trigger: '.o_app[data-menu-xmlid="ssi_hr.menu_root_human_resource"]',
            },
            {
                content: "Open the Timesheets menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_timesheet.timesheet_menu"]',
            },
            {
                content: "Open the Attendance Schedule Change menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_attendance_schedule_change.attendance_schedule_change_menu"]',
            },
            {
                content: "Attendance Schedule Change list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Attendance Schedule Change)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ];
    };

    // IK: docs/attendance_schedule_change/01-create.md
    tour.register(
        "ssi_attendance_schedule_change_attendance_schedule_change_create",
        {
            test: true,
            url: "/web",
        },
        [].concat(openAttendanceScheduleChangeList(), [
            // Flow 2 — Click the New button.
            {
                content: "Click New",
                trigger: ".o_list_button_add",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is open in edit mode",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only.
                },
            },

            // Flow 3 — Fill in the required fields.
            {
                content: "Select the Employee",
                trigger: ".o_field_many2one[name='employee_id'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR ASC Employee Create",
            },
            {
                content: "Pick the Employee from the dropdown",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(TOUR ASC Employee Create)",
                in_modal: false,
            },
            {
                content: "Select the Type",
                trigger: ".o_field_many2one[name='type_id'] input",
                run: "text TOUR ASC Type",
            },
            {
                content: "Pick the Type from the dropdown",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(TOUR ASC Type)",
                in_modal: false,
            },
            {
                content: "Select the Reason",
                trigger: ".o_field_many2one[name='reason_id'] input",
                run: "text TOUR ASC Reason",
            },
            {
                content: "Pick the Reason from the dropdown",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(TOUR ASC Reason)",
                in_modal: false,
            },
            {
                // The fixture timesheet has an explicit manual document
                // number (not the default "/"), so it can be searched by
                // name like any other many2one — relying on domain
                // uniqueness plus a blind click on the first autocomplete
                // result is unsafe: a race between the employee_id
                // onchange (which recomputes allowed_timesheet_ids) and
                // opening the dropdown can leave the result list stale,
                // and an unfiltered click can land on the "Create ..."
                // quick-create option instead of the real record.
                content: "Select the # Timesheet",
                trigger: ".o_field_many2one[name='timesheet_id'] input",
                run: "text TOUR-ASC-TS-CREATE",
            },
            {
                content: "Pick the Timesheet from the dropdown",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(TOUR-ASC-TS-CREATE)",
                in_modal: false,
            },

            // Flow 4 — Details tab, Add a line.
            {
                content: "Add a detail line",
                trigger:
                    ".o_field_x2many[name='detail_ids'] .o_field_x2many_list_row_add a",
            },
            {
                // Without "run", tour 14.0 types "Test" into the input, the
                // search finds nothing and the dropdown stays closed.
                content: "Open the Attendance Schedule dropdown",
                trigger:
                    ".o_field_x2many[name='detail_ids'] .o_selected_row .o_field_many2one[name='schedule_id'] input",
                run: "click",
            },
            {
                content: "Pick the first slot of the timesheet",
                // ":visible" on the container must precede ":eq": closed
                // dropdowns of the header fields stay in the DOM.
                trigger:
                    ".ui-autocomplete:visible .ui-menu-item:not(.o_m2o_start_typing) a:eq(0)",
                in_modal: false,
            },
            {
                // A new line never gets "o_field_empty", so the gate waits
                // for the year of the fixture slots instead.
                content: "Old time is filled from the slot",
                trigger:
                    ".o_field_x2many[name='detail_ids'] .o_selected_row .o_field_widget[name='old_date_start']:contains('/2026')",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Fill in New Date Start",
                trigger:
                    ".o_field_x2many[name='detail_ids'] .o_selected_row .o_field_widget[name='date_start'] input",
                run: "text 01/05/2026 09:00:00",
            },
            {
                content: "Fill in New Date End",
                trigger:
                    ".o_field_x2many[name='detail_ids'] .o_selected_row .o_field_widget[name='date_end'] input",
                run: "text 01/05/2026 17:00:00",
            },

            // Flow 5 — Click Save.
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },

            // Post-Condition — a new record is created in Draft status.
            {
                content: "Record is saved",
                trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Status is Draft",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/attendance_schedule_change/02-edit.md
    tour.register(
        "ssi_attendance_schedule_change_attendance_schedule_change_edit",
        {
            test: true,
            url: "/web",
        },
        [].concat(openAttendanceScheduleChangeList(), [
            // Flow 2 — Find and open the record to edit.
            {
                content: "Open the record",
                trigger:
                    ".o_data_row:contains(TOUR ASC Employee Edit) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Record is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Click the Edit button",
                trigger: ".o_form_button_edit",
            },
            {
                content: "Form is now editable",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only.
                },
            },

            // Flow 3 — Change the Date.
            {
                content: "Change the Date",
                trigger: ".o_field_widget[name='date'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text 01/20/2026",
            },

            // Flow 4 — Change the new time on the Details line.
            {
                content: "Open the first detail line for editing",
                trigger:
                    ".o_field_x2many[name='detail_ids'] .o_data_row:first .o_data_cell:first",
            },
            {
                content: "Change New Date End",
                trigger:
                    ".o_field_x2many[name='detail_ids'] .o_selected_row .o_field_widget[name='date_end'] input",
                run: "text 01/01/2026 13:00:00",
            },

            // Flow 5 — Click Save.
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },

            // Post-Condition — the record is updated with the new values.
            {
                content: "Record is saved",
                trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/attendance_schedule_change/03-delete.md
    tour.register(
        "ssi_attendance_schedule_change_attendance_schedule_change_delete",
        {
            test: true,
            url: "/web",
        },
        [].concat(openAttendanceScheduleChangeList(), [
            // Flow 2 — Open the record to delete.
            // Deleting from the FORM's Action menu is more deterministic
            // than the list checkbox in 14.0 (patterns.md §I).
            {
                content: "Open the record",
                trigger:
                    ".o_data_row:contains(TOUR ASC Employee Delete) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Record is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },

            // Flow 3 — Click Action > Delete.
            {
                content: "Open the Action menu",
                trigger: ".o_cp_action_menus button:contains(Action)",
            },
            {
                content: "Click Delete",
                trigger: ".o_cp_action_menus .o_menu_item a",
                run: function () {
                    var $delete = $(".o_cp_action_menus .o_menu_item a").filter(
                        function () {
                            return $(this).text().trim() === "Delete";
                        }
                    );
                    $delete[0].click();
                },
            },

            // Flow 4 — Click OK to confirm.
            {
                content: "Confirm deletion",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },

            // After delete, 14.0 can display the NEXT record instead of
            // returning to the list. Click the breadcrumb explicitly.
            {
                content: "Click the Attendance Schedule Change breadcrumb",
                trigger:
                    ".breadcrumb-item.o_back_button a:contains(Attendance Schedule Change)",
            },

            // Post-Condition — the record is permanently removed.
            {
                content: "Record is removed from the list",
                trigger:
                    ".o_list_view:not(:has(.o_data_row:contains(TOUR ASC Employee Delete)))",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/attendance_schedule_change/04-confirm.md
    tour.register(
        "ssi_attendance_schedule_change_attendance_schedule_change_confirm",
        {
            test: true,
            url: "/web",
        },
        [].concat(openAttendanceScheduleChangeList(), [
            // Flow 2 — Open the record to confirm.
            {
                content: "Open the record",
                trigger:
                    ".o_data_row:contains(TOUR ASC Employee Confirm) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },

            // Flow 3 — Click the Confirm button.
            {
                content: "Click the Confirm button",
                trigger: ".o_statusbar_buttons button[name='action_confirm']",
                extra_trigger: ".o_form_view",
            },

            // Flow 4 — Click OK on the confirmation dialog.
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },

            // Post-Condition — status changes to Waiting for Approval.
            {
                content: "Status is Waiting for Approval",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='confirm'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/attendance_schedule_change/05-approve.md
    tour.register(
        "ssi_attendance_schedule_change_attendance_schedule_change_approve",
        {
            test: true,
            url: "/web",
        },
        [].concat(openAttendanceScheduleChangeList(), [
            // Flow 2 — Open the record to approve.
            {
                content: "Open the record",
                trigger:
                    ".o_data_row:contains(TOUR ASC Employee Approve) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },

            // Flow 3 — Click the Approve button.
            {
                content: "Click the Approve button",
                trigger: ".o_statusbar_buttons button[name='action_approve_approval']",
                extra_trigger: ".o_form_view",
            },

            // Flow 4 — Click OK on the confirmation dialog.
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },

            // Post-Condition — all approval levels fulfilled: the document
            // is automatically finished, status jumps straight to Done.
            // This model has no Done button
            // (_automatically_insert_done_button = False).
            {
                content: "Status is Done",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='done'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/attendance_schedule_change/06-reject.md
    tour.register(
        "ssi_attendance_schedule_change_attendance_schedule_change_reject",
        {
            test: true,
            url: "/web",
        },
        [].concat(openAttendanceScheduleChangeList(), [
            // Flow 2 — Open the record to reject.
            {
                content: "Open the record",
                trigger:
                    ".o_data_row:contains(TOUR ASC Employee Reject) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },

            // Flow 3 — Click the Reject button.
            {
                content: "Click the Reject button",
                trigger: ".o_statusbar_buttons button[name='action_reject_approval']",
                extra_trigger: ".o_form_view",
            },

            // Flow 4 — Click OK on the confirmation dialog.
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },

            // Post-Condition — status changes to Rejected.
            {
                content: "Status is Rejected",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='reject'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/attendance_schedule_change/10-cancel.md
    tour.register(
        "ssi_attendance_schedule_change_attendance_schedule_change_cancel",
        {
            test: true,
            url: "/web",
        },
        [].concat(openAttendanceScheduleChangeList(), [
            // Flow 2 — Open the record to cancel.
            {
                content: "Open the record",
                trigger:
                    ".o_data_row:contains(TOUR ASC Employee Cancel) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },

            // Flow 3 — Click the Cancel button.
            // type="action" (opens base_select_cancel_reason_action) — the
            // rendered `name` is a resolved numeric action id, so this
            // targets the button by its label instead (selectors.md §4).
            {
                content: "Click the Cancel button",
                trigger: ".o_statusbar_buttons button:enabled:contains('Cancel')",
                extra_trigger: ".o_form_view",
            },

            // Flow 4 — In the wizard, select the Cancellation Reason.
            {
                content: "Wizard is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Select the cancellation reason",
                trigger:
                    ".o_field_widget[name='cancel_reason_id'] .o_radio_item label:contains(TOUR ASC Cancel Reason)",
            },

            // Flow 5 — Click Confirm. The wizard's own Confirm button
            // carries confirm="Are you sure?" — a SECOND dialog stacks on
            // top of the wizard (overview.md, "confirm= di dalam wizard").
            {
                content: "Confirm the wizard",
                trigger: ".modal-footer button[name='action_confirm']",
            },

            // Flow 6 — Click OK on the confirmation dialog.
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },

            // Post-Condition — status changes to Cancelled.
            {
                content: "Status is Cancelled",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='cancel'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/attendance_schedule_change/12-restart.md
    tour.register(
        "ssi_attendance_schedule_change_attendance_schedule_change_restart",
        {
            test: true,
            url: "/web",
        },
        [].concat(openAttendanceScheduleChangeList(), [
            // Flow 2/3 — The default list has no active state filter, so
            // the Cancelled fixture is already visible here — open it
            // directly.
            {
                content: "Open the record",
                trigger:
                    ".o_data_row:contains(TOUR ASC Employee Restart) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },

            // Flow 4 — Click the Restart button.
            {
                content: "Click the Restart button",
                trigger: ".o_statusbar_buttons button[name='action_restart']",
                extra_trigger: ".o_form_view",
            },

            // Flow 5 — Click OK on the confirmation dialog.
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },

            // Post-Condition — status returns to Draft.
            {
                content: "Status is Draft",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );
});
