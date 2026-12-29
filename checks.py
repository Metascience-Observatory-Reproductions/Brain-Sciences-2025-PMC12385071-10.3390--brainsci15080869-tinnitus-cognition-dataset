"""Consistency checks on Tinnitus_Cognitive_Function_Raw_Data.csv (the Zenodo data file, Sheet1)
against the paper's Tables 1-3 and its Methods. Needs NumPy and SciPy.
Observation 8 also reruns replay.py's recipe with other seeds as a control.
"""
import csv
import os
import zipfile

import numpy as np
from scipy import stats

rows = list(csv.DictReader(open("Tinnitus_Cognitive_Function_Raw_Data.csv", newline="")))
T = [r for r in rows if r["Group"] == "Tinnitus"]
C = [r for r in rows if r["Group"] == "Non-Tinnitus"]


def num(rs, c):
    return np.array([float(r[c]) for r in rs])


def msd(x):
    return f"{x.mean():.2f} ± {x.std(ddof=1):.2f}"


def count(rs, c, v):
    return sum(r[c] == v for r in rs)


n_obs = 0


def obs(title):
    global n_obs
    n_obs += 1
    print(f"\n{n_obs}. {title}")


obs("Group sizes")
print(f"   Tinnitus rows: {len(T)}, Non-Tinnitus rows: {len(C)} (paper: n = 120 and 120)")

obs("Table 1, continuous: file mean ± SD (paper)")
print(f"   Age, tinnitus:     {msd(num(T, 'Age'))}  (paper 72.34 ± 6.54)")
print(f"   Age, non-tinnitus: {msd(num(C, 'Age'))}  (paper 70.21 ± 5.87)")
a, b = num(T, "Age"), num(C, "Age")
sp = np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
print(f"   Age Cohen's d from the file: {(a.mean() - b.mean()) / sp:.2f}; "
      f"t-test p = {stats.ttest_ind(a, b).pvalue:.3f} (paper d = 0.34, p = 0.034)")
t_pub = (72.34 - 70.21) / np.sqrt(6.54 ** 2 / 120 + 5.87 ** 2 / 120)
print(f"   t-test from the paper's own means and SDs: t = {t_pub:.2f}, "
      f"p = {2 * stats.t.sf(t_pub, 238):.3f}")

obs("Table 1, categories: file count (paper count), per group")
TABLE1 = [("Gender", "Male", 64, 58), ("Gender", "Female", 56, 62),
          ("Education", "No Formal", 8, 6), ("Education", "Primary", 28, 24),
          ("Education", "Secondary", 52, 50), ("Education", "Tertiary", 32, 40),
          ("Hearing_Loss", "1", 70, 40), ("Depression", "1", 45, 22),
          ("Poor_Sleep", "1", 62, 38), ("Hypertension", "1", 68, 52),
          ("Diabetes", "1", 36, 30), ("Stroke", "1", 10, 6)]
same = 0
for c, v, pt, pc in TABLE1:
    ft, fc = count(T, c, v), count(C, c, v)
    same += (ft == pt) + (fc == pc)
    print(f"   {c + '=' + v:22s} tinnitus {ft:3d} ({pt:3d})   non-tinnitus {fc:3d} ({pc:3d})")
print(f"   {same} of {2 * len(TABLE1)} file counts equal the paper's count")
print(f"   Table 1 row 'Hearing Aid Use' (paper 28 and 14): no such column in the file; "
      f"columns are {', '.join(rows[0].keys())}")

obs("Table 2: Mini-Cog and SPMSQ, file mean ± SD (paper)")
TABLE2 = [("Tinnitus", T, "2.87 ± 1.14", "6.95 ± 1.42"),
          ("Non-Tinnitus", C, "3.52 ± 1.06", "8.02 ± 1.18"),
          ("Subjective", [r for r in T if r["Tinnitus_Type"] == "Subjective"], "2.75 ± 1.12", "6.80 ± 1.38"),
          ("Objective", [r for r in T if r["Tinnitus_Type"] == "Objective"], "3.30 ± 1.10", "7.55 ± 1.33"),
          ("Unilateral", [r for r in T if r["Tinnitus_Laterality"] == "Unilateral"], "3.10 ± 1.08", "7.20 ± 1.35"),
          ("Bilateral", [r for r in T if r["Tinnitus_Laterality"] == "Bilateral"], "2.68 ± 1.15", "6.75 ± 1.39")]
for name, rs, pm, ps in TABLE2:
    print(f"   {name:13s} n={len(rs):3d}  Mini-Cog {msd(num(rs, 'Mini_Cog'))} ({pm})  "
          f"SPMSQ {msd(num(rs, 'SPMSQ'))} ({ps})")
for c in ("Mini_Cog", "SPMSQ"):
    for a_name, b_name in (("Subjective", "Objective"), ("Unilateral", "Bilateral")):
        ra = [x for x in TABLE2 if x[0] == a_name][0][1]
        rb = [x for x in TABLE2 if x[0] == b_name][0][1]
        p = stats.ttest_ind(num(ra, c), num(rb, c)).pvalue
        print(f"   t-test {c} {a_name} vs {b_name} from the file: p = {p:.3f}")
print("   (paper p-values: Mini-Cog 0.038 and 0.045; SPMSQ 0.022 and 0.033)")
for c in ("Mini_Cog", "SPMSQ"):
    print(f"   t-test {c} tinnitus vs non-tinnitus from the file: p = "
          f"{stats.ttest_ind(num(T, c), num(C, c)).pvalue:.2g}")

obs("Table 3: subgroup sizes and mean THI ± SD, file (paper)")
vas = num(T, "VAS_Severity")
thi = num(T, "THI_Score")
mini = num(T, "Mini_Cog")
spm = num(T, "SPMSQ")
impaired = (mini <= 2) | (10 - spm >= 3)
TABLE3 = [("VAS 0-3 (Mild)", (vas <= 3), 30, "18.25 ± 6.80", 4),
          ("VAS 4-6 (Moderate)", (vas >= 4) & (vas <= 6), 50, "42.10 ± 9.75", 18),
          ("VAS 7-10 (Severe)", vas >= 7, 40, "68.45 ± 11.30", 26)]
dur = np.array([r["Tinnitus_Duration"] for r in T])
for lab, pn, pthi, pimp in (("<6 months", 20, "22.40 ± 8.10", 2), ("6-12 months", 30, "36.85 ± 10.50", 7),
                            ("1-5 years", 40, "51.30 ± 12.00", 16), (">5 years", 30, "64.90 ± 11.45", 23)):
    TABLE3.append(("Duration " + lab, dur == lab, pn, pthi, pimp))
for name, m, pn, pthi, pimp in TABLE3:
    print(f"   {name:22s} n={m.sum():3d} ({pn:3d})  THI {msd(thi[m])} ({pthi})  "
          f"impaired {impaired[m].sum():3d} ({pimp:3d})")
print("   'impaired' here: Mini_Cog <= 2 or 10 - SPMSQ >= 3, reading SPMSQ as the number of correct answers")
print(f"   VAS values in the file: {sorted(set(int(v) for v in vas))}")

obs("Values outside the instruments' stated ranges, and non-integer scores")
print(f"   Age < 60 (inclusion 'age 60 years or older'): {int((num(rows, 'Age') < 60).sum())} rows, "
      f"min {num(rows, 'Age').min():.2f}")
mc = num(rows, "Mini_Cog")
print(f"   Mini_Cog (scored 0-5 in whole points): {int((mc != np.round(mc)).sum())} of {len(mc)} non-integer; "
      f"{int((mc < 0).sum())} below 0, {int((mc > 5).sum())} above 5; range {mc.min():.2f} to {mc.max():.2f}")
s = num(rows, "SPMSQ")
print(f"   SPMSQ (10 items): {int((s != np.round(s)).sum())} of {len(s)} non-integer; "
      f"{int((s > 10).sum())} above 10; range {s.min():.2f} to {s.max():.2f}")
print(f"   THI_Score, tinnitus rows (25 items, 0-100): {int((thi != np.round(thi)).sum())} of {len(thi)} non-integer; "
      f"{int((thi < 0).sum())} below 0; range {thi.min():.2f} to {thi.max():.2f}")

obs("Constant cells")
for c in ("Tinnitus_Type", "Tinnitus_Laterality", "Tinnitus_Duration", "THI_Score", "VAS_Severity"):
    print(f"   {c}, non-tinnitus rows: values {sorted(set(r[c] for r in C))}")

obs("Control: the same recipe with other seeds")
from replay import generate as _g  # noqa: E402  (same recipe, seed changed below)
import replay  # noqa: E402

orig = np.random.RandomState
best = []
for seed in list(range(0, 101)) + [1234, 12345, 2024, 2025]:
    np.random.RandomState = lambda _s, _seed=seed: orig(_seed)
    gen = replay.generate()
    np.random.RandomState = orig
    k = 0
    for gi, rs in enumerate((T, C)):
        for c, arr in gen[gi].items():
            for j, r in enumerate(rs):
                v = arr[j]
                k += (r[c] == str(v)) if isinstance(v, str) else (
                    abs(float(r[c]) - (round(float(v), 2) if c in replay.ROUNDED else float(v))) < 1e-9)
    best.append((k, seed))
best.sort(reverse=True)
print("   cells equal to the file (of 3240), best five seeds: "
      + ", ".join(f"seed {s}: {k}" for k, s in best[:5]))
print("   (with category probabilities near 1/2 or above, many 0/1 and label cells agree by chance)")
print(f"   best seed other than 42: {[b for b in best if b[1] != 42][0][1]} with "
      f"{[b for b in best if b[1] != 42][0][0]} cells")

obs("Workbook properties (only if the downloaded file is in sources/)")
p = "sources/Tinnitus_Cognitive_Function_Raw_Data.xlsx"
if os.path.exists(p):
    z = zipfile.ZipFile(p)
    core = z.read("docProps/core.xml").decode()
    app = z.read("docProps/app.xml").decode()
    import re
    for tag in ("dc:creator", "cp:lastModifiedBy", "dcterms:created", "dcterms:modified"):
        m = re.search(rf"<{tag}[^>]*>([^<]*)</{tag}>|<{tag}/>", core)
        print(f"   {tag}: {(m.group(1) if m else None) or '(empty)'}")
    for tag in ("Application", "AppVersion", "Company"):
        m = re.search(rf"<{tag}>([^<]*)</{tag}>|<{tag}/>", app)
        print(f"   {tag}: {(m.group(1) if m else None) or '(empty)'}")
else:
    print("   skipped: sources/Tinnitus_Cognitive_Function_Raw_Data.xlsx not present")
