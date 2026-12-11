# Late Delivery Report — Submission

## How to run

```bash
python app.py
```

Open: `http://127.0.0.1:5000`

(If Flask is not installed yet, run `pip install -r requirements.txt` first.)

## My first prompt

Tool: Cursor

> Context: Building a local late-delivery report web app in Python. Read `Assumptions.md`, `p3_shipments.csv`, and `p3_holidays.txt` first.
>
> Task: Create `data_loader.py` to load and parse the input files.
>
> Requirements:
> - Load `p3_shipments.csv` and `p3_holidays.txt` using relative paths anchored to the repo root (no hardcoded laptop paths).
> - Ignore comment lines (`#`) and blank lines in `p3_holidays.txt`.
> - Parse timestamps supporting both `YYYY-MM-DD HH:MM` and `DD/MM/YYYY HH:MM` (specifically handling `SF4101`). Leave empty `delivered_at` values as `None`.
> - Expose clean functions returning:
>   1. A list of structured shipment records (`shipment_id`, `hub`, `created_at`, `promised_by`, `delivered_at`).
>   2. A per-hub holiday mapping (`dict[str, set[date]]`).
>
> Constraints:
> - Use only the Python standard library.
> - Do not implement report calculations or any web UI in this step.
>
> make the code easy to read and understand

## Assumptions I made

- **Missing delivery timestamps:** Shipments `SF4001`, `SF4004`, `SF4005`, `SF4006`, `SF4007`, `SF4008`, `SF4012`, `SF4015`, `SF4017`, `SF4024`, `SF4025`, `SF4026`, and `SF4028` have no `delivered_at` value; since their deadlines passed on or before `2026-12-08`, they are counted as due and breached.
- **Promised delivery date falling on a holiday:** `2026-12-06` is a holiday for `PNQ-HADP` and `BLR-KORA`, so deadlines on that date shift to `2026-12-07 23:59` (`SF4102` becomes on time; `SF4020` stays breached).
- **Deliveries made on holidays:** `SF4009` and `SF4010` keep their recorded `2026-12-06` delivery timestamps (`SF4009` on time, `SF4010` breached).
- **Exact deadline delivery:** `SF4100` delivered at `2026-12-03 23:59` is treated as on time (`delivered_at <= effective_promised_by`).
- **Inconsistent date format:** `SF4101` (`04/12/2026 18:30`) is parsed as `DD/MM/YYYY HH:MM` (4 Dec 2026 18:30) and counted as on time.
- **Invalid promised delivery date:** `SF4103` has `promised_by` (`2026-12-03`) earlier than `created_at` (`2026-12-04`), so it is excluded from hub metrics and listed separately.
- **Breach percentage & sorting:** `(breached / shipments_due) * 100` rounded to 1 decimal, sorted descending by breach percentage.

## One thing the AI got wrong and how I caught it

When rendering `templates/index.html`, the initial CSS did not set explicit `color` and `background` on `body`, `th`, and `td`. In dark-mode browser views, the table text blended into the dark background and appeared blank. I caught it by visually inspecting the rendered page screenshot and fixed it by setting explicit light-background and dark-text colors.

## One bug I hit and how I fixed it

Running `python app.py` initially failed to find `Flask` because the default `python` on `PATH` was MSYS2 Python 3.14 (externally managed, without `pip`), while `pip install -r requirements.txt` had installed Flask into Windows Python 3.10. I resolved it by running the app with the Python 3.10 interpreter (`py -3.10 app.py`) where Flask was installed.

## What I would do with more time

- Add a date picker or query parameter to recompute the report for any report date.
- Add drill-down views per hub showing individual breached and on-time shipments.
- Add CSV upload support and automated CI checks running `unittest` on every push.
