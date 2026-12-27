# Approve Attendance Schedule Change

> **Module:** `ssi_attendance_schedule_change`
>
> **Model:** `attendance_schedule_change`
>
> **Menu:** Human Resource > Timesheets > Attendance Schedule Change
>
> **Actor:** approver on the pending approval level
>
> **State:** `confirm` → `done`
>
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` grants `approve_ok` to the approver of the
  pending level (see the _Standard_ `policy.template`).
- **Access:** User is registered as an approver on the pending approval level (group
  _Attendance Schedule Change — Validator_ in the _Standard_ `approval.template`).

## Flow

1. Open the **Human Resource > Timesheets > Attendance Schedule Change** menu.
2. Open the record to approve.
3. Click the **Approve** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- When all approval levels are fulfilled, status changes to **Done** automatically and
  the new start and end time are written to the schedule slots. The document number is
  assigned.
- Approval is refused with an error when the conditions of `04-confirm` no longer hold,
  or a slot was changed after it was added to the document.
