# Body Kinect Wellness — Monthly Events Upload

This repo turns the monthly class/workshop schedule image sent by the Body Kinect
Wellness Center owner into a CSV that can be imported into the WordPress events
plugin (The Events Calendar CSV import).

## Layout

```
schedules/            The owner's monthly schedule images (source of truth)
  2026-12.png
events/               Upload-ready CSVs, one per month — these get imported to WordPress
  2026-12.csv
archive/              Older months (2023-12 → 2025-07) in the previous schedule-template
                      layout, kept from the retired Excel workbook. Reference only;
                      NOT upload-ready.
tools/
  validate_csv.py     Check a CSV before uploading it (Python 3 standard library only)
AGENTS.md             Instructions for AI agents doing the monthly update
```

All month files are named `YYYY-MM` (e.g. `2026-12`) so they sort chronologically
and a schedule image pairs with its CSV by name.

## Monthly workflow

1. **Add the schedule image.** Save the owner's image as `schedules/YYYY-MM.<ext>`
   (e.g. `schedules/2027-01.png`). PNG/JPG/PDF preferred. iPhone HEIC photos can be
   converted on macOS with:
   `sips -s format jpeg IMG_1234.HEIC --out schedules/2027-01.jpg`.
   If the schedule spans several images, use `2027-01-1.png`, `2027-01-2.png`, ...
2. **Create the CSV.** Ask an AI agent to "create the events CSV for 2027-01". It
   follows [AGENTS.md](AGENTS.md) and writes `events/2027-01.csv`. (Or write it
   yourself in the format below.)
3. **Validate:** `python3 tools/validate_csv.py events/2027-01.csv`
4. **Review** the CSV against the image. Always check the dates and times yourself.
5. **Upload** `events/YYYY-MM.csv` in WordPress → Events → Import → CSV File.
6. **Commit:** `git add schedules events && git commit -m "Add 2027-01 events"`.

## CSV format

Applies from `2027-01` on. Files through `2026-12` were uploaded before the
organizer column was added and are kept exactly as uploaded.

```
Event Start Date,Event Start Time,Event End Date,Event End Time,Event Name,Event Category,Event Venue Name,Event Organizer Name,Event Description
2026-12-03,1030,2026-12-03,1130,Chair yoga with Ryin,Yoga,Body Kinect Wellness Center,Ryin Sanatna,"This class is suitable for everyone. ..."
```

| Column | Format | Notes |
|---|---|---|
| Event Start Date / End Date | `YYYY-MM-DD` | Usually the same day |
| Event Start Time / End Time | 24-hour `HHMM` | e.g. `0900`, `1830`. Classes are 60 minutes unless the image says otherwise |
| Event Name | text | Include the instructor (e.g. `with Ryin`) using the previous months' naming |
| Event Category | `Yoga`, `Wellness Center`, or `Workshop` | Existing WordPress categories |
| Event Venue Name | `Body Kinect Wellness Center` | |
| Event Organizer Name | exact WordPress organizer name | "with Ryin/Tami/Terri" → `Ryin Sanatna` / `Tami Richards` / `Terri Balog`. Everything else → `Guest Instructor`. The instructor's first name stays in the Event Name |
| Event Description | text, optional | Reuse the standard text for recurring classes (see AGENTS.md) |
