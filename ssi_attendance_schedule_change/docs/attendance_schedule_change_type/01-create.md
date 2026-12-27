# Create Attendance Schedule Change Type

> **Module:** `ssi_attendance_schedule_change`
>
> **Model:** `attendance_schedule_change_type`
>
> **Menu:** Human Resource > Configuration > Attendance > Attendance Schedule Change >
> Attendance Schedule Change Type
>
> **Actor:** user in group _Attendance Schedule Change Type_

## Pre-Condition

- **Access:** User is in group _Attendance Schedule Change Type_.

## Flow

1. Open the **Human Resource > Configuration > Attendance > Attendance Schedule Change >
   Attendance Schedule Change Type** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Name** _(required)_: Enter the name of the type.
   - **Code** _(required)_: Enter a unique code. Enter **/** to generate the code later
     with the **Generate Code** button.
4. Open the **Reason Configuration** tab:
   - **Reason Selection Method** _(required)_: **Manual**, **Domain** (default) or
     **Python Code**.
   - **Reasons**: When the method is **Manual**, select the allowed reasons.
   - **Reason Domain**: When the method is **Domain**, enter the domain expression.
   - **Reason Python Code**: When the method is **Python Code**, enter code that assigns
     a list of reason IDs to `result`.
5. Click **Save**.

## Post-Condition

- A new attendance schedule change type record is created and active.
- It becomes selectable as the **Type** on `attendance_schedule_change` records.
