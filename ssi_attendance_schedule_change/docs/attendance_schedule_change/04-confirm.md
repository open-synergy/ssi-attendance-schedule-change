# Confirm Attendance Schedule Change

> **Module:** `ssi_attendance_schedule_change`
>
> **Model:** `attendance_schedule_change`
>
> **Menu:** Human Resource > Timesheets > Attendance Schedule Change
>
> **Actor:** user in group _Attendance Schedule Change — User_
>
> **State:** `draft` → `confirm`
>
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft** and it has at least one line that changes a slot.
- **Data:** The **# Timesheet** is **In Progress**, and no line refers to a slot that
  already has attendance or belongs to another timesheet.
- **Config:** An active `policy.template` grants `confirm_ok` for state `draft` to the
  actor's group (see the _Standard_ `policy.template`).
- **Config:** An active `approval.template` with at least one approver level matches the
  record (see the _Standard_ `approval.template`).
- **Access:** User is in group _Attendance Schedule Change — User_.

## Flow

1. Open the **Human Resource > Timesheets > Attendance Schedule Change** menu.
2. Open the record to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**.
- Confirmation is refused with an error when there is no line, the timesheet is not in
  progress, a slot has attendance or belongs to another timesheet, or a line changes
  nothing.
