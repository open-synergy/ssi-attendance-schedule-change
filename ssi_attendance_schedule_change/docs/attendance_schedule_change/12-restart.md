# Restart Attendance Schedule Change

> **Module:** `ssi_attendance_schedule_change`
>
> **Model:** `attendance_schedule_change`
>
> **Menu:** Human Resource > Timesheets > Attendance Schedule Change
>
> **Actor:** user in group _Attendance Schedule Change — User_
>
> **State:** `cancel` → `draft`
>
> **Requires:** `10-cancel`

## Pre-Condition

- **Record:** Status is **Cancelled**.
- **Config:** An active `policy.template` grants `restart_ok` for state `cancel` to the
  actor's group (see the _Standard_ `policy.template`).
- **Access:** User is in group _Attendance Schedule Change — User_.

## Flow

1. Open the **Human Resource > Timesheets > Attendance Schedule Change** menu.
2. Open the record to restart.
3. Click the **Restart** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status returns to **Draft**.
