# Create Attendance Schedule Change Reason

> **Module:** `ssi_attendance_schedule_change`
>
> **Model:** `attendance_schedule_change_reason`
>
> **Menu:** Human Resource > Configuration > Attendance > Attendance Schedule Change >
> Attendance Schedule Change Reason
>
> **Actor:** user in group _Attendance Schedule Change Reason_

## Pre-Condition

- **Access:** User is in group _Attendance Schedule Change Reason_.

## Flow

1. Open the **Human Resource > Configuration > Attendance > Attendance Schedule Change >
   Attendance Schedule Change Reason** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Name** _(required)_: Enter the name of the reason.
   - **Code** _(required)_: Enter a unique code. Enter **/** to generate the code later
     with the **Generate Code** button.
4. Click **Save**.

## Post-Condition

- A new attendance schedule change reason record is created and active.
- It becomes selectable as the **Reason** on `attendance_schedule_change` records.
