# Create Attendance Schedule Change

> **Module:** `ssi_attendance_schedule_change`
>
> **Model:** `attendance_schedule_change`
>
> **Menu:** Human Resource > Timesheets > Attendance Schedule Change
>
> **Actor:** user in group _Attendance Schedule Change — User_
>
> **State:** `—` → `draft`

## Pre-Condition

- **Config:** An active `policy.template` for this model grants `confirm_ok` (state
  `draft`), `cancel_ok` (states `draft`, `confirm`) and `restart_ok` (state `cancel`) to
  the relevant groups — see the _Standard_ `policy.template` shipped with this module
  (`mixin.policy`).
- **Config:** An active `approval.template` for this model exists — see the _Standard_
  `approval.template`, a single level approved by group _Attendance Schedule Change —
  Validator_ (`mixin.multiple_approval`).
- **Config:** An active `sequence.template` for this model exists — see the _Standard_
  `sequence.template` shipped with this module (`mixin.sequence`).
- **Data:** The **Employee** has an `hr.timesheet` in state **Open** (**In Progress**)
  with attendance schedule slots already created (**Create Schedules**).
- **Data:** An `attendance_schedule_change_type` record exists (see
  `attendance_schedule_change_type/01-create.md`).
- **Access:** User is in group _Attendance Schedule Change — User_.

## Flow

1. Open the **Human Resource > Timesheets > Attendance Schedule Change** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the header fields:
   - **Employee** _(required)_: Automatically filled from the current user's linked
     employee record. Change if needed.
   - **Department**, **Manager**, **Job Position**: Automatically filled from
     **Employee**. Read-only.
   - **Date** _(required)_: Defaults to today. Change if needed.
   - **Type** _(required)_: Select the type of change. It determines which **Reason**
     values are offered.
   - **Reason**: Select a reason, filtered to those allowed by the **Type**.
   - **# Timesheet** _(required)_: Select one of the employee's timesheets that are **In
     Progress**.
4. Open the **Details** tab and click **Add a line**. Repeat for each slot to change:
   - **Attendance Schedule** _(required)_: Select the slot by its start and end time.
     Only slots of the selected **# Timesheet** without complete attendance are listed.
   - **Old Date Start**, **Old Date End**: Automatically filled from the slot.
     Read-only.
   - **New Date Start** _(required)_: Enter the new start time.
   - **New Date End** _(required)_: Enter the new end time. It must be after **New Date
     Start**.
5. Click **Save**.

## Post-Condition

- A new document is created in **Draft** status.
- Each line shows the previous and the new time of one slot. The slots themselves are
  not changed yet.
- The document number stays **/** until the document is **Done**.
