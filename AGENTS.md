# AGENTS.md

Instructions for AI agents working in this repo. Read [README.md](README.md) for the
human-facing overview.

## Purpose

Each month the owner of Body Kinect Wellness Center sends an image of the upcoming
class/workshop schedule. Your job is to turn that image into an upload-ready CSV at
`events/YYYY-MM.csv`, which the maintainer imports into WordPress
(The Events Calendar CSV import). There is no spreadsheet step. The image is the
source and the CSV is the output.

Worked example: `schedules/2026-12.png` → `events/2026-12.csv`. Compare the two
before your first run to see how the calendar maps to rows.

**Already uploaded:** everything in `events/` through `2026-12` is live on the site.
Never edit those files. They predate the organizer column, so they have one fewer
column than new months. New months start at `2027-01`.

## Reporting to the user: precise at the bottom

The user finds long text blocks hard to follow, but likes a friendly tone.
- **Opening:** keep it light and fun. A sentence or two of casual chat is welcome.
- **The end of every reply** must be two short, precise sections, in this order:
  1. **What I did:** 1–3 bullets (file written, validator result).
  2. **What I need from you:** a numbered list of specific questions or actions,
     one line each. Write "Nothing" if there are none.
- No long paragraphs anywhere. If you include the event table (date, time, name,
  organizer), put it before the two closing sections.

## Task: "Create the events CSV for YYYY-MM"

1. **Find the image(s):** `schedules/YYYY-MM.*` (or `schedules/YYYY-MM-1.*`, `-2.*`, ...
   for multi-page schedules). If none exist, check the repo root for a newly
   dropped image. If you find one, move it to `schedules/YYYY-MM.<ext>`. Otherwise
   stop and ask for the image. Do not invent a schedule. If the file is HEIC and
   you can't read it, convert it with `sips -s format jpeg <in> --out <out>.jpg`
   (macOS) or ask the user.
2. **Read the schedule carefully.** One row per event cell on the calendar.
   - Calendar grids show leading/trailing days from adjacent months. **Skip events
     in previous-month cells** (they were uploaded last month). **Include events in
     next-month cells** shown on this month's image (e.g. Jan 1 on the December
     schedule). Next month's CSV must then not duplicate them. Check the previous
     month's CSV for spillover before writing a new one.
   - Holiday/closure cells (e.g. "Merry Christmas") have no events.
   - Sidebar text (pricing, review QR codes, address) is not an event.
   - Typos on the image (e.g. "RESTORITIVE") are corrected in the event name.
3. **Look at the previous months** in `events/` for naming, category and
   description conventions, and reuse them exactly when the class is the same.
   Instructor names usually aren't on the image (see the mapping below).
4. **Write `events/YYYY-MM.csv`** using the exact header and formats below, sorted by
   start date then start time.
5. **Validate:** `python3 tools/validate_csv.py events/YYYY-MM.csv`. Fix all errors.
   A warning for an event on the 1st of next month is fine if the image shows it.
6. **Report back** using the format in "Reporting to the user". Put anything
   ambiguous or unreadable (blurry times, a new class, an unclear category) under
   "What I need from you". Never silently guess. The 60-minute default and the
   Guest Instructor default are standing rules, not questions.
7. Do not upload anything to WordPress and do not commit unless asked.

## CSV contract

```
Event Start Date,Event Start Time,Event End Date,Event End Time,Event Name,Event Category,Event Venue Name,Event Organizer Name,Event Description
```

- Dates: `YYYY-MM-DD`. End date is normally the same as the start date.
- Times: 24-hour `HHMM` with leading zero (`0900`, `1030`, `1830`). Convert
  "6:30 PM" / "630 PM" → `1830`. A time with no AM/PM is PM if it's an evening
  class by convention (e.g. "630" → `1830`).
- **Duration: every event is 60 minutes unless the image states an end time**
  (e.g. "1:30 PM – 3 PM" → `1330`–`1500`). This is the standing rule, not an
  assumption to flag.
- Event Category: one of `Yoga`, `Wellness Center`, `Workshop`.
  - `Yoga`: regular yoga classes (Chair yoga, Community Yoga, holiday yoga classes).
  - `Wellness Center`: meditation, sound baths/journeys, Reiki, restorative/nidra sessions.
  - `Workshop`: crafts and other one-off workshops.
- Event Venue Name: always `Body Kinect Wellness Center` unless the image says otherwise.
- Event Organizer Name: required. Must **exactly** match an organizer in the
  WordPress calendar. See "Organizers" below.
- Quote fields containing commas (any standard CSV writer does this). UTF-8, no BOM.

### Organizers

The only valid values for `Event Organizer Name` (the validator enforces this list.
Update `ORGANIZERS` in `tools/validate_csv.py` if the WordPress calendar changes):

| Organizer (exact) | Who |
|---|---|
| `Ryin Sanatna` | "with Ryin" in an event name |
| `Tami Richards` | |
| `Terri Balog` | |
| `Guest Instructor` | **Default.** Every event with no "with <name>", plus anyone not listed above (currently Ashley, Annemarie) |

- Keep the instructor's first name in the event title (e.g. `Sound Journey with
  Annemarie`). Only the organizer column uses the exact WordPress name.
- An event with several instructors gets one organizer: the listed one if any,
  otherwise `Guest Instructor`.
- Rule: "with Ryin" → `Ryin Sanatna`, "with Tami" → `Tami Richards`, "with Terri"
  → `Terri Balog`. Anything else, including no "with" at all → `Guest Instructor`.
- Ashley's and Annemarie's last names are pending from the owner. Until they're
  added as WordPress organizers (and to `ORGANIZERS`), use `Guest Instructor`.

### Known event names (image text → Event Name)

Taken from `events/2026-12.csv`. If a new month's image differs (a new class or a
possible instructor change), ask rather than assume.

| On the image | Event Name | Category | Organizer |
|---|---|---|---|
| CHAIR YOGA | Chair yoga with Ryin | Yoga | Ryin Sanatna |
| MEDITATION | Meditation | Wellness Center | Guest Instructor |
| RESTORE YOGA & SOUND | Restorative Yoga & Sound Journey with Ashley & Annemarie | Wellness Center | Guest Instructor |
| REIKI RESTORITIVE YOGA | Reiki Restorative Yoga | Wellness Center | Guest Instructor |
| CRAFT NIGHT | Craft Night | Workshop | Guest Instructor |
| NEW YEARS DAY INTENTION YOGA CLASS | New Year's Day Intention Yoga | Yoga | Guest Instructor |

Earlier months also used: `Community Yoga` (Yoga), `Sound Journey with Annemarie`,
`Sound Bath Journey with Annemarie`, `Yoga Nidra & Sound Bath Journey with Ashley & Annemarie`
(Wellness Center, Guest Instructor), `Oyster Craft with Annemarie` (Workshop, Guest Instructor).

### Standard descriptions (reuse verbatim)

| Event Name contains | Description |
|---|---|
| Chair yoga | This class is suitable for everyone. Within this class, our asanas are performed in a chair or in standing. Emphasis is on range of motion, stretching, strengthening, balance and breath work. |
| Community Yoga | This class is suitable for all yoga levels and for all ages. Come move, stretch, balance, relax and have fun. |

Leave the description empty for other events unless the image provides one.
Don't write marketing copy.

## Repo conventions

- Month files are named `YYYY-MM` everywhere (`schedules/`, `events/`, `archive/`).
- `events/` = upload-ready. Files through `2026-12` are already uploaded, so don't edit them. `archive/` = old 2023–2025 schedule-template layout from
  the retired Excel workbook, reference only. Never upload from or write to `archive/`.
- No dependencies: `tools/validate_csv.py` uses only the Python 3 standard library.
