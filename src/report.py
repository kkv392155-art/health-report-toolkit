"""Generate plain-language health reports from wearable summary data.

Input: JSON with sleep/activity fields (see examples/sample-input.json).
Missing fields are reported as data gaps, never as abnormalities:
a watch that was charging or not worn produces gaps, not findings.
"""
import json, sys

def fmt(v, suffix=""):
    return "no data (gap)" if v is None else f"{v}{suffix}"

def morning(d):
    s = d.get("sleep", {})
    lines = [f"# Morning Sleep Report — {d.get('date','')}",
             f"- Duration: {fmt(s.get('duration_h'),' h')}",
             f"- Deep: {fmt(s.get('deep_h'),' h')} | REM: {fmt(s.get('rem_h'),' h')}",
             f"- Awakenings: {fmt(s.get('awakenings'))}",
             f"- vs 7-day average: {fmt(s.get('vs_7day'))}",
             f"- Resting heart rate: {fmt(d.get('resting_hr'),' bpm')}"]
    if s.get("duration_h") is not None and s["duration_h"] < 6:
        lines.append("- Suggestion: short night — a 20-30 min midday nap helps.")
    elif s.get("duration_h") is None:
        lines.append("- Note: no sleep record synced; may mean watch not worn.")
    else:
        lines.append("- Suggestion: keep the current routine.")
    return "\n".join(lines)

def evening(d):
    a = d.get("activity", {})
    lines = [f"# Evening Activity Report — {d.get('date','')}",
             f"- Steps: {fmt(a.get('steps'))} (7-day avg {fmt(a.get('steps_7day_avg'))})",
             f"- Heart rate avg/range: {fmt(a.get('hr_avg'))} / {fmt(a.get('hr_min'))}-{fmt(a.get('hr_max'))} bpm",
             f"- HRV: {fmt(a.get('hrv_ms'),' ms')}",
             f"- SpO2 avg: {fmt(a.get('spo2_avg'),'%')} (single low readings may be measurement error)"]
    steps, avg = a.get("steps"), a.get("steps_7day_avg")
    if steps is not None and avg:
        pct = round((steps - avg) / avg * 100)
        lines.append(f"- Activity vs weekly average: {pct:+d}%")
    lines.append("- Suggestion: 10-15 min walk after meals.")
    return "\n".join(lines)

if __name__ == "__main__":
    data = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
    print(morning(data)); print(); print(evening(data))
