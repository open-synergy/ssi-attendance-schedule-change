# Activate Attendance Schedule Change Type

> **Module:** `ssi_attendance_schedule_change`
>
> **Model:** `attendance_schedule_change_type`
>
> **Menu:** Human Resource > Configuration > Attendance > Attendance Schedule Change >
> Attendance Schedule Change Type
>
> **Actor:** user in group _Attendance Schedule Change Type_
>
> **Active:** `false` → `true`
>
> **Requires:** `04-deactivate`

## Pre-Condition

- **Record:** The record is currently archived.
- **Access:** User is in group _Attendance Schedule Change Type_.

## Flow

1. Open the **Human Resource > Configuration > Attendance > Attendance Schedule Change >
   Attendance Schedule Change Type** menu.
2. Enable the **Archived** filter in the search bar.
3. Select one or more records to reactivate (check the checkbox).
4. Click **Action** > **Unarchive**.

## Post-Condition

- The records are restored and appear again in the default list view.
