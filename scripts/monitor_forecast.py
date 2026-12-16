"""Evaluate archived 7-day forecasts against closed restaurant days (Python 3.10+)."""
import argparse
import csv
import html
import json
import math
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

WIB = timezone(timedelta(hours=7))
UNITS = {"gram": "gram", "ml": "milliliter", "milliliter": "milliliter",
         "piece": "piece", "pcs": "piece"}


def amount(value):
    result = float(value)
    if not math.isfinite(result) or result < 0:
        raise ValueError("Jumlah tidak valid")
    return result


def evaluate(snapshot, rows, today):
    tenant = snapshot["tenant"]
    data = snapshot["forecast"]
    version = data["modelVersion"]
    if not tenant or not version or snapshot["source"] not in ("contoh", "operasional"):
        raise ValueError("Identitas snapshot tidak lengkap")
    days = [date.fromisoformat(x) for x in data["dates"]]
    issued = datetime.fromisoformat(snapshot["captured_at"].replace("Z", "+00:00"))
    if len(days) != 7 or any(d != days[0] + timedelta(days=i) for i, d in enumerate(days)):
        raise ValueError("Periode harus tujuh hari berurutan")
    if not issued.tzinfo or issued.astimezone(WIB).date() >= days[0]:
        raise ValueError("Prediksi harus dicatat sebelum periode target dalam WIB")
    if days[-1] >= today:
        raise ValueError("Periode belum selesai")
    actual = defaultdict(dict)
    for r in rows:
        d = date.fromisoformat(r["day"])
        key = r["ingredient_id"]
        if r["tenant_id"] != tenant or d not in days or d in actual[key]:
            raise ValueError("Tenant, tanggal, atau duplikat data aktual")
        actual[key][d] = (UNITS[r["unit"]], amount(r["actual"]))
    groups = defaultdict(list)
    seen = set()
    details = []
    for item in data["items"]:
        key = item.get("ingredientId") or item["id"]
        if not key or key in seen:
            raise ValueError("ID bahan tidak unik")
        seen.add(key)
        unit = UNITS[item.get("baseUnit") or item["unit"]]
        series = actual.get(key, {})
        if any(u != unit for u, _ in series.values()):
            raise ValueError("Satuan berbeda")
        if item["weeklyTotal"] is None or len(series) != 7:
            details.append([key, unit, None, None, "Data belum lengkap"])
            continue
        pred = amount(item["weeklyTotal"])
        used = sum(v for _, v in series.values())
        groups[unit].append((pred, used))
        details.append([key, unit, pred, used, "Tinjau riwayat" if item.get("reliable") is False
                        else "Lebih" if pred > used else "Kurang" if pred < used else "Sesuai"])
    if not seen:
        raise ValueError("Snapshot kosong")
    scores = {}
    for unit, pairs in groups.items():
        denominator = sum(a for _, a in pairs)
        errors = [p - a for p, a in pairs]
        scores[unit] = dict(n=len(pairs), mae=sum(map(abs, errors)) / len(errors),
                            wape_pct=100 * sum(map(abs, errors)) / denominator if denominator else None,
                            bias_pct=100 * sum(errors) / denominator if denominator else None)
    return dict(source=snapshot["source"], tenant=tenant, model=version,
                start=str(days[0]), end=str(days[-1]), scored=sum(x["n"] for x in scores.values()),
                total=len(seen), actual_only=sorted(set(actual) - seen), metrics=scores, details=details)


def report(result):
    def display(x):
        if x is None:
            return "—"
        if isinstance(x, float):
            return f"{x:.2f}".replace(".", ",")
        return html.escape(str(x))

    def table(head, rows):
        return ("<table><thead><tr>" + "".join(f"<th>{x}</th>" for x in head) +
                "</tr></thead><tbody>" + "".join("<tr>" + "".join(
                    f"<td>{display(x)}</td>" for x in row) + "</tr>" for row in rows) +
                "</tbody></table>")

    scores = [[u, m["n"], m["wape_pct"], m["bias_pct"], m["mae"]]
              for u, m in result["metrics"].items()]
    return f"""<!doctype html><html lang="id"><meta charset="utf-8">
<title>Tumbass | Evaluasi prediksi bahan</title>
<style>body{{font:16px/1.5 Inter,Arial,sans-serif;margin:5% auto;max-width:940px;color:#132e44}}
table{{border-collapse:collapse;width:100%}}th,td{{padding:9px;text-align:right;border-bottom:1px solid #cedce5}}
th:first-child,td:first-child{{text-align:left}}th{{background:#154b67;color:white}}h2{{margin:32px 0 8px}}
b{{color:#a54d00}}tr:nth-child(even){{background:#eff6fa}}</style>
<b>TUMBASS / DATA {display(result['source']).upper()}</b><h1>Evaluasi prediksi bahan</h1>
<p>{display(result['tenant'])} · {result['start']} hingga {result['end']} WIB · {display(result['model'])}</p>
<h2>{result['scored']} dari {result['total']} bahan dapat dinilai</h2>
<p>{len(result['actual_only'])} bahan aktual tidak memiliki prediksi. Hasil hanya mencakup bahan dengan tujuh hari lengkap.</p>
{table(['Satuan','Bahan','WAPE (%)','Bias (%)','MAE'], scores)}
<p>Bias positif berarti prediksi berlebih. Bias negatif berarti prediksi kurang. Persentase tidak dihitung bila seluruh pemakaian dalam satu satuan bernilai nol.</p>
<h2>Periksa sebelum memesan bahan</h2>
{table(['ID bahan','Satuan','Prediksi','Pemakaian','Catatan'],result['details'])}
<p>Tinjau perubahan resep, ketersediaan stok dan hari tutup sebelum mengubah rencana pembelian.</p></html>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("actual", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with args.actual.open(encoding="utf-8-sig", newline="") as handle:
        result = evaluate(json.loads(args.snapshot.read_text(encoding="utf-8-sig")),
                          csv.DictReader(handle), datetime.now(WIB).date())
    args.output.mkdir(parents=True, exist_ok=True)
    stem = result["start"] + "-" + result["source"]
    (args.output / (stem + ".html")).write_text(report(result), encoding="utf-8")
    (args.output / (stem + ".json")).write_text(json.dumps(result, indent=2, allow_nan=False), encoding="utf-8")
    print(result["scored"], "/", result["total"], result["metrics"])

