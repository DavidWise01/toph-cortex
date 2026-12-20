"""Recompute the archived observations with Python 3. No network required."""
from datetime import date
from decimal import Decimal as D, getcontext
import json
from pathlib import Path

getcontext().prec = 40
record = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"), parse_float=D)
catalog = record["catalog"]
physics = record["physics"]
c = D(physics["c_m_per_s"])

def verify(ok, label):
    if not ok:
        raise ValueError(label)

comparison = record["comparison"]
start = date.fromisoformat(comparison["titled_readme"]["git_author_date"][:10])
end = date.fromisoformat(record["observation_date"])
verify((end - start).days == comparison["calendar_days_from_titled_readme_to_observation"] == 44, "date interval")
verify(comparison["observed"].casefold() == comparison["archived"].casefold(), "name")
topic_map, course = catalog["map"], catalog["course"]
verify(len(topic_map["fields"]) * topic_map["topics_per_field"] == topic_map["displayed_total"]
       == course["modules"] * course["lessons_per_module"] == catalog["library"]["distinct_lesson_links"] == 120, "lesson counts")
atlas = catalog["atlas"]
verify(len(atlas["branches"]) == 16 and sum(atlas["branches"].values()) == atlas["sum_of_listed_labs"] == 77, "atlas")

def clock(beta, gap):
    proper = 2 * gap / c
    gamma = 1 / (1 - D(beta)**2).sqrt()
    lab = proper * gamma
    return proper * 10**9, lab * 10**9, gamma, beta * c * lab

def redshift(radius, local_nm):
    rate = (1 - D(1) / radius).sqrt()
    distant = local_nm / rate
    return distant, 100 * rate, 1 / rate - 1, c / (1000 * distant)

total = 0
for label, model, n in [("light_clock", clock, 6), ("redshift", redshift, 4)]:
    table = physics[label]
    rows = table["observed"]
    verify(len(rows) == len({tuple(row[:2]) for row in rows}) == n, label)
    for row in rows:
        verify(len(row) == len(table["columns"]) == 6, "column count")
        for name, value, observed in zip(table["columns"][2:], model(*row[:2]), row[2:]):
            rounded = value.quantize(D(1).scaleb(value.adjusted() - 5)) if value else D(0)
            verify(rounded == observed, f"{label} {row[:2]} {name}: {rounded} vs {observed}")
            total += 1
    print(f"{label}: {n} settings, {4*n} matching readings")
verify(total == record["verification"]["model_readings"] == 40, "total")
m = physics["muon"]
expected = m["rest_us"] * m["gamma_rounded"]
diff = m["cern_measured_us"] - expected
verify(round(expected, 7) == m["predicted_us_display"], "muon prediction")
verify(round(diff, 7) == m["measured_minus_predicted_us_display"], "residual")
verify(abs(diff) < m["cern_reported_uncertainty_us"], "reported uncertainty")
print(f"Muon comparison (microseconds): expected {expected}, measured minus expected {diff}")
print(f"PASS | observed {end} | {(end-start).days} calendar days | {total} model readings")
