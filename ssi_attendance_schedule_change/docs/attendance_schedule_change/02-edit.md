# Edit Attendance Schedule Change

> **Module:** `ssi_attendance_schedule_change`
>
> **Model:** `attendance_schedule_change`
>
> **Menu:** Human Resource > Timesheets > Attendance Schedule Change
>
> **Actor:** user in group _Attendance Schedule Change — User_
>
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Access:** User is in group _Attendance Schedule Change — User_.

## Flow

1. Open the **Human Resource > Timesheets > Attendance Schedule Change** menu.
2. Find and open the record to edit.
3. Change **Date**, **Type**, **Reason**, or **# Timesheet** as needed — the same
   constraints described in `01-create` apply.
4. In the **Details** tab, click a line to change it, or **Add a line**:
   - **Attendance Schedule** _(required)_: Select the slot to change.
   - **New Date Start** _(required)_: Enter the new start time.
   - **New Date End** _(required)_: Enter the new end time.
5. Click **Save**.

## Post-Condition

- The record is updated with the new values.
