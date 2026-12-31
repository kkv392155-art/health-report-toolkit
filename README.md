# Health Report Toolkit

A privacy-first template toolkit for turning wearable health data
(sleep, steps, heart rate, HRV, SpO2) into clear twice-daily reports.

## Why
Raw health numbers are hard to read. This toolkit provides:
- A morning sleep-report format (duration, deep/REM, awakenings, 7-day comparison)
- An evening activity-report format (steps, heart-rate range, HRV, SpO2)
- Gap-aware rules: missing data often means the watch was charging
  or not worn — gaps are reported as gaps, never as abnormalities
- Plain-language explanations with one actionable suggestion per report

## Privacy
- No real health data is included in this repository
- All examples use synthetic sample data
- Designed for local/private analysis only; health data should never
  be sent to third-party AI services

## Disclaimer
Not medical advice and not real-time monitoring. Synced wearable data
can lag and contain measurement error. Consult a doctor for symptoms
or persistent abnormal readings.

## Structure
- `templates/morning-sleep-report.md`
- `templates/evening-activity-report.md`
- `examples/sample-day.md` (synthetic data)

## Quick start
```bash
python3 src/report.py examples/sample-input.json
```
See `docs/design.md` for principles and `docs/roadmap.md` for plans.
