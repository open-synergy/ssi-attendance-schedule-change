# Deactivate Attendance Schedule Change Type

> **Module:** `ssi_attendance_schedule_change`
>
> **Model:** `attendance_schedule_change_type`
>
> **Menu:** Human Resource > Configuration > Attendance > Attendance Schedule Change >
> Attendance Schedule Change Type
>
> **Actor:** user in group _Attendance Schedule Change Type_
>
> **Active:** `true` → `false`
>
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The record is currently active.
- **Access:** User is in group _Attendance Schedule Change Type_.

## Flow

1. Open the **Human Resource > Configuration > Attendance > Attendance Schedule Change >
   Attendance Schedule Change Type** menu.
2. Select one or more records to deactivate (check the checkbox).
3. Click **Action** > **Archive**.
4. Click **OK** to confirm.

## Post-Condition

- The records are archived and no longer appear in the default list view.
- Archived records cannot be selected as the **Type** on a new document.
