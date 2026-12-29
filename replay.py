"""Regenerate the Zenodo data file Tinnitus_Cognitive_Function_Raw_Data.xlsx (Sheet1) from
NumPy's legacy RandomState(42) and compare every cell with the transcription in
Tinnitus_Cognitive_Function_Raw_Data.csv. Writes compare.csv; exits 1 on any mismatch.

NumPy only. The recipe is the program in the README's "Finding" section: one seed, the tinnitus
group's 120 rows drawn column by column, then the non-tinnitus group's 120 rows.
"""
import csv
import sys

import numpy as np

N = 120
CATEGORICAL = {"Gender", "Education", "Tinnitus_Type", "Tinnitus_Laterality", "Tinnitus_Duration"}
COLUMNS = ["Age", "Gender", "Education", "Hearing_Loss", "Depression", "Poor_Sleep",
           "Hypertension", "Diabetes", "Stroke", "Mini_Cog", "SPMSQ", "Tinnitus_Type",
           "Tinnitus_Laterality", "Tinnitus_Duration", "THI_Score", "VAS_Severity"]
ROUNDED = {"Age", "Mini_Cog", "SPMSQ", "THI_Score"}  # stored as round(value, 2)

# Paper Table 1 and Table 2 (tinnitus, non-tinnitus); counts out of n = 120 per group
GROUPS = [
    dict(name="Tinnitus", age=(72.34, 6.54), gender=(64, 56), education=(8, 28, 52, 32),
         comorbid=(70, 45, 62, 68, 36, 10), mini_cog=(2.87, 1.14), spmsq=(6.95, 1.42)),
    dict(name="Non-Tinnitus", age=(70.21, 5.87), gender=(58, 62), education=(6, 24, 50, 40),
         comorbid=(40, 22, 38, 52, 30, 6), mini_cog=(3.52, 1.06), spmsq=(8.02, 1.18)),
]
COMORBID = ["Hearing_Loss", "Depression", "Poor_Sleep", "Hypertension", "Diabetes", "Stroke"]


def generate():
    rng = np.random.RandomState(42)
    out = []  # one dict of column -> array per group
    for gi, g in enumerate(GROUPS):
        col = {}
        col["Age"] = rng.normal(g["age"][0], g["age"][1], N)
        col["Gender"] = rng.choice(["Male", "Female"], N, p=[c / 120 for c in g["gender"]])
        col["Education"] = rng.choice(["No Formal", "Primary", "Secondary", "Tertiary"], N,
                                      p=[c / 120 for c in g["education"]])
        for name, k in zip(COMORBID, g["comorbid"]):
            col[name] = rng.choice([1, 0], N, p=[k / 120, 1 - k / 120])
        col["Mini_Cog"] = rng.normal(g["mini_cog"][0], g["mini_cog"][1], N)
        col["SPMSQ"] = rng.normal(g["spmsq"][0], g["spmsq"][1], N)
        if gi == 0:
            col["Tinnitus_Type"] = rng.choice(["Subjective", "Objective"], N, p=[100 / 120, 20 / 120])
            col["Tinnitus_Laterality"] = rng.choice(["Unilateral", "Bilateral"], N, p=[50 / 120, 70 / 120])
            col["Tinnitus_Duration"] = rng.choice(["<6 months", "6-12 months", "1-5 years", ">5 years"], N,
                                                  p=[20 / 120, 30 / 120, 40 / 120, 30 / 120])
            col["THI_Score"] = rng.normal(42, 20, N)
            col["VAS_Severity"] = rng.randint(0, 11, N)
        out.append(col)
    return out


def main():
    with open("Tinnitus_Cognitive_Function_Raw_Data.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    gen = generate()
    header = ["sheet_row", "Group"]
    for c in COLUMNS:
        header += [f"{c}_published", f"{c}_generated", f"{c}_diff"]
    per_col = {}  # (group, column) -> [reproduced, total]
    constant_ok = constant_tot = 0
    out_rows = []
    for i, r in enumerate(rows):
        gi = 0 if i < N else 1
        j = i - gi * N
        assert r["Group"] == GROUPS[gi]["name"], (i, r["Group"])
        line = [r["sheet_row"], r["Group"]]
        for c in COLUMNS:
            pub = r[c]
            if c not in gen[gi]:
                # tinnitus columns of the non-tinnitus rows: constants, nothing drawn
                line += [pub, "", ""]
                constant_tot += 1
                constant_ok += pub in ("None", "0", "0.0")
                continue
            v = gen[gi][c][j]
            key = (GROUPS[gi]["name"], c)
            per_col.setdefault(key, [0, 0])
            per_col[key][1] += 1
            if c in CATEGORICAL:
                ok = pub == str(v)
                line += [pub, str(v), ""]
            else:
                g = float(v)
                p = float(pub)
                shown = round(g, 2) if c in ROUNDED else g
                ok = abs(p - shown) < 1e-9
                d = p - g
                line += [pub, repr(g) if c in ROUNDED else str(int(v)), "0" if d == 0 else f"{d:.2e}"]
            per_col[key][0] += ok
        out_rows.append(line)
    with open("compare.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(out_rows)

    ok = tot = 0
    for (grp, c), (k, n) in per_col.items():
        print(f"{grp:13s} {c:20s} {k:3d} of {n} cells reproduced")
        ok += k
        tot += n
    print(f"Constant cells (non-tinnitus rows, tinnitus columns): {constant_ok} of {constant_tot} are 'None' or 0")
    print(f"{ok} of {tot} generated cells reproduced (NumPy RandomState(42), one program).")
    if ok != tot or constant_ok != constant_tot:
        sys.exit(1)


if __name__ == "__main__":
    main()
