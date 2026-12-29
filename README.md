# Reproducing data in "Tinnitus and Cognition in the Elderly: Unraveling the Impact of Symptom Burden on Cognitive Decline" with a random number generator

**Summary**

- The paper's data file on Zenodo, `Tinnitus_Cognitive_Function_Raw_Data.xlsx` (240 participant
  rows), is reproduced in full: all 3,240 cells of its 27 varying group-columns equal the output
  of one NumPy program seeded with `np.random.RandomState(42)`, and the remaining 600 cells are
  the constants "None" and 0.
- Age, Mini-Cog, SPMSQ and THI scores are `normal(mean, SD)` draws rounded to 2 decimals, with the
  means and SDs printed in the paper's Table 1 and Table 2. Gender, education, the six
  comorbidities and the tinnitus categories are `choice()` draws whose probabilities are the
  paper's counts divided by 120; VAS is `randint(0, 11)`.
- The paper presents the file as the study's data: "The datasets generated and analyzed during the
  current study are publicly available in the Zenodo repository" (Data Availability Statement),
  from 240 participants who gave written informed consent (Section 2.1). No disclosure of
  simulated data was found.
- The file does not reproduce the paper's tables: 3 of 24 Table 1 counts, none of the Table 2
  means and none of the Table 3 subgroup sizes or THI means equal the file's values.

**Paper.** Alshehri S., Al Hatem A. A. S. "Tinnitus and Cognition in the Elderly: Unraveling the
Impact of Symptom Burden on Cognitive Decline." *Brain Sciences* 2025; 15(8): 869.
[doi:10.3390/brainsci15080869](https://doi.org/10.3390/brainsci15080869) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12385071).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** The Data Availability Statement cites the Zenodo DOI
   [10.5281/zenodo.16079325](https://doi.org/10.5281/zenodo.16079325); the record is
   [zenodo.org/records/16079326](https://zenodo.org/records/16079326) and its one file is
   `Tinnitus_Cognitive_Function_Raw_Data.xlsx` (21,003 bytes, MD5
   32d93f3a7cc3afcfe2c893d085480023). Zenodo's API reported the record as restricted on
   2026-12-29; an Internet Archive copy is at
   `https://web.archive.org/web/20250816013140/https://zenodo.org/records/16079326/files/Tinnitus_Cognitive_Function_Raw_Data.xlsx`.
   The values are in sheet `Sheet1`, cells A1:Q241 (header row 1, tinnitus group rows 2-121,
   non-tinnitus group rows 122-241). `Tinnitus_Cognitive_Function_Raw_Data.csv` in this
   repository is a transcription of every cell, with a `sheet_row` column added, so you can check
   it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Brain-Sciences-2025-PMC12385071-10.3390--brainsci15080869-tinnitus-cognition-dataset.git
   cd Brain-Sciences-2025-PMC12385071-10.3390--brainsci15080869-tinnitus-cognition-dataset
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy
   versions. `checks.py` also needs SciPy.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Tinnitus      Age                  120 of 120 cells reproduced
   Tinnitus      Gender               120 of 120 cells reproduced
   Tinnitus      Education            120 of 120 cells reproduced
   Tinnitus      Hearing_Loss         120 of 120 cells reproduced
   Tinnitus      Depression           120 of 120 cells reproduced
   Tinnitus      Poor_Sleep           120 of 120 cells reproduced
   Tinnitus      Hypertension         120 of 120 cells reproduced
   Tinnitus      Diabetes             120 of 120 cells reproduced
   Tinnitus      Stroke               120 of 120 cells reproduced
   Tinnitus      Mini_Cog             120 of 120 cells reproduced
   Tinnitus      SPMSQ                120 of 120 cells reproduced
   Tinnitus      Tinnitus_Type        120 of 120 cells reproduced
   Tinnitus      Tinnitus_Laterality  120 of 120 cells reproduced
   Tinnitus      Tinnitus_Duration    120 of 120 cells reproduced
   Tinnitus      THI_Score            120 of 120 cells reproduced
   Tinnitus      VAS_Severity         120 of 120 cells reproduced
   Non-Tinnitus  Age                  120 of 120 cells reproduced
   Non-Tinnitus  Gender               120 of 120 cells reproduced
   Non-Tinnitus  Education            120 of 120 cells reproduced
   Non-Tinnitus  Hearing_Loss         120 of 120 cells reproduced
   Non-Tinnitus  Depression           120 of 120 cells reproduced
   Non-Tinnitus  Poor_Sleep           120 of 120 cells reproduced
   Non-Tinnitus  Hypertension         120 of 120 cells reproduced
   Non-Tinnitus  Diabetes             120 of 120 cells reproduced
   Non-Tinnitus  Stroke               120 of 120 cells reproduced
   Non-Tinnitus  Mini_Cog             120 of 120 cells reproduced
   Non-Tinnitus  SPMSQ                120 of 120 cells reproduced
   Constant cells (non-tinnitus rows, tinnitus columns): 600 of 600 are 'None' or 0
   3240 of 3240 generated cells reproduced (NumPy RandomState(42), one program).
   ```
   Success is the last line `3240 of 3240 ...` and exit status 0. It writes `compare.csv`, with
   the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** In a plain Python session:
   ```python
   import numpy as np
   rng = np.random.RandomState(42)
   age = rng.normal(72.34, 6.54, 120)
   gender = rng.choice(['Male', 'Female'], 120, p=[64/120, 56/120])
   print(np.round(age[:5], 2))
   print(gender[:5])
   ```
   It prints:
   ```
   [75.59 71.44 76.58 82.3  70.81]
   ['Male' 'Female' 'Male' 'Female' 'Female']
   ```
   These are Sheet1 cells B2:B6 (Age 75.59, 71.44, 76.58, 82.3, 70.81) and C2:C6 (Gender Male,
   Female, Male, Female, Female), the first five tinnitus participants.

## Dataset

The paper describes a cross-sectional study of 240 adults aged 60 or older, 120 with chronic
tinnitus and 120 without: "This cross-sectional study was conducted between August 2024 and May
2025 at the KKU medical city clinics of Otolaryngology, King Khalid University, Kingdom of Saudi
Arabia." and "written informed consent was obtained from all participants prior to data
collection" (2.1). Cognition was measured with the Mini-Cog, "with a total score ranging from 0
to 5", and the SPMSQ, which "consists of 10 orientation and calculation items" (2.4.1); tinnitus
burden with the THI, "a 25-item instrument producing a total score from 0 to 100", and a VAS
"from 0 (no tinnitus) to 10 (extreme severity)" (2.4.3).

The Data Availability Statement reads: "The datasets generated and analyzed during the current
study are publicly available in the Zenodo repository." and "This ensures transparency and
enables full replication of the study findings." The Zenodo record's file has one sheet with 17
columns: `Group`, `Age`, `Gender`, `Education`, six 0/1 comorbidity columns, `Mini_Cog`,
`SPMSQ`, and five tinnitus columns (`Tinnitus_Type`, `Tinnitus_Laterality`,
`Tinnitus_Duration`, `THI_Score`, `VAS_Severity`).

## Finding

Every varying cell of the file is reproduced by this program:

```python
import csv

import numpy as np

N = 120  # participants per group
rng = np.random.RandomState(42)

# ---- Tinnitus group: sheet rows 2-121 ----
# Normal means and SDs are the paper's Table 1 and Table 2 values;
# category probabilities are the paper's counts divided by 120.
t_age = rng.normal(72.34, 6.54, N)                                     # Age
t_gender = rng.choice(["Male", "Female"], N, p=[64 / 120, 56 / 120])   # Gender
t_education = rng.choice(["No Formal", "Primary", "Secondary", "Tertiary"], N,
                         p=[8 / 120, 28 / 120, 52 / 120, 32 / 120])    # Education
t_hearing_loss = rng.choice([1, 0], N, p=[70 / 120, 50 / 120])         # Hearing_Loss
t_depression = rng.choice([1, 0], N, p=[45 / 120, 75 / 120])           # Depression
t_poor_sleep = rng.choice([1, 0], N, p=[62 / 120, 58 / 120])           # Poor_Sleep
t_hypertension = rng.choice([1, 0], N, p=[68 / 120, 52 / 120])         # Hypertension
t_diabetes = rng.choice([1, 0], N, p=[36 / 120, 84 / 120])             # Diabetes
t_stroke = rng.choice([1, 0], N, p=[10 / 120, 110 / 120])              # Stroke
t_mini_cog = rng.normal(2.87, 1.14, N)                                 # Mini_Cog
t_spmsq = rng.normal(6.95, 1.42, N)                                    # SPMSQ
t_type = rng.choice(["Subjective", "Objective"], N, p=[100 / 120, 20 / 120])    # Tinnitus_Type
t_laterality = rng.choice(["Unilateral", "Bilateral"], N, p=[50 / 120, 70 / 120])  # Tinnitus_Laterality
t_duration = rng.choice(["<6 months", "6-12 months", "1-5 years", ">5 years"], N,
                        p=[20 / 120, 30 / 120, 40 / 120, 30 / 120])    # Tinnitus_Duration
t_thi = rng.normal(42, 20, N)                                          # THI_Score
t_vas = rng.randint(0, 11, N)                                          # VAS_Severity, 0-10

# ---- Non-tinnitus group: sheet rows 122-241, same stream continued ----
c_age = rng.normal(70.21, 5.87, N)                                     # Age
c_gender = rng.choice(["Male", "Female"], N, p=[58 / 120, 62 / 120])   # Gender
c_education = rng.choice(["No Formal", "Primary", "Secondary", "Tertiary"], N,
                         p=[6 / 120, 24 / 120, 50 / 120, 40 / 120])    # Education
c_hearing_loss = rng.choice([1, 0], N, p=[40 / 120, 80 / 120])         # Hearing_Loss
c_depression = rng.choice([1, 0], N, p=[22 / 120, 98 / 120])           # Depression
c_poor_sleep = rng.choice([1, 0], N, p=[38 / 120, 82 / 120])           # Poor_Sleep
c_hypertension = rng.choice([1, 0], N, p=[52 / 120, 68 / 120])         # Hypertension
c_diabetes = rng.choice([1, 0], N, p=[30 / 120, 90 / 120])             # Diabetes
c_stroke = rng.choice([1, 0], N, p=[6 / 120, 114 / 120])               # Stroke
c_mini_cog = rng.normal(3.52, 1.06, N)                                 # Mini_Cog
c_spmsq = rng.normal(8.02, 1.18, N)                                    # SPMSQ
# The tinnitus columns of these rows hold "None" and 0; nothing is drawn for them.

# ---- Write Sheet1: numeric scores rounded to 2 decimals ----
header = ["Group", "Age", "Gender", "Education", "Hearing_Loss", "Depression",
          "Poor_Sleep", "Hypertension", "Diabetes", "Stroke", "Mini_Cog", "SPMSQ",
          "Tinnitus_Type", "Tinnitus_Laterality", "Tinnitus_Duration", "THI_Score",
          "VAS_Severity"]
with open("generated_sheet1.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    for i in range(N):
        writer.writerow(["Tinnitus", round(t_age[i], 2), t_gender[i], t_education[i],
                         t_hearing_loss[i], t_depression[i], t_poor_sleep[i],
                         t_hypertension[i], t_diabetes[i], t_stroke[i],
                         round(t_mini_cog[i], 2), round(t_spmsq[i], 2), t_type[i],
                         t_laterality[i], t_duration[i], round(t_thi[i], 2), t_vas[i]])
    for i in range(N):
        writer.writerow(["Non-Tinnitus", round(c_age[i], 2), c_gender[i], c_education[i],
                         c_hearing_loss[i], c_depression[i], c_poor_sleep[i],
                         c_hypertension[i], c_diabetes[i], c_stroke[i],
                         round(c_mini_cog[i], 2), round(c_spmsq[i], 2), "None",
                         "None", "None", 0, 0])
```

- **Numeric scores: 840 cells.** Age, Mini_Cog and SPMSQ in both groups, and THI_Score in the
  tinnitus group, are normal draws rounded to 2 decimals. The means and SDs are the paper's own:
  Age 72.34 ± 6.54 and 70.21 ± 5.87 (Table 1); Mini-Cog 2.87 ± 1.14 and 3.52 ± 1.06, SPMSQ
  6.95 ± 1.42 and 8.02 ± 1.18 (Table 2). THI uses 42 ± 20, which is not printed in the paper.
- **Categories: 2,280 cells.** Gender, Education, the six comorbidities (as 1/0) and tinnitus
  type, laterality and duration are `choice()` draws. Each probability is a count from the
  paper divided by 120: Table 1 for gender, education and comorbidities (for example
  hearing loss 70 and 40), the "n =" of Table 2 for type (100 subjective, 20 objective) and
  laterality (50 unilateral, 70 bilateral), and the "n =" of Table 3 for duration (20, 30, 40,
  30).
- **VAS_Severity: 120 cells**, `randint(0, 11)`, whole numbers 0-10 with equal probability.
- **Order.** One seed for the whole file. The tinnitus group's columns are drawn left to right,
  then the non-tinnitus group's; the five tinnitus columns of the non-tinnitus rows are constants
  ("None", 0) and take no draws.
- No column is derived from another.
- The paper does not say that any of the data were simulated or generated.

To run and check it, see "How to reproduce" above.

## Published vs generated values

First and last rows of each group; numeric generated values are shown rounded to 2 decimals as
stored. `compare.csv` has every cell of all 16 data columns.

<table>
<tr><th rowspan="2">Sheet row</th><th rowspan="2">Group</th><th colspan="2">Age</th><th colspan="2">Gender</th><th colspan="2">Education</th><th colspan="2">Mini_Cog</th><th colspan="2">SPMSQ</th><th colspan="2">THI_Score</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>Tinnitus</td><td>75.59</td><td>75.59</td><td>Male</td><td>Male</td><td>Secondary</td><td>Secondary</td><td>2.17</td><td>2.17</td><td>6.94</td><td>6.94</td><td>34.69</td><td>34.69</td></tr>
<tr><td>3</td><td>Tinnitus</td><td>71.44</td><td>71.44</td><td>Female</td><td>Female</td><td>Tertiary</td><td>Tertiary</td><td>2.43</td><td>2.43</td><td>5.31</td><td>5.31</td><td>45.69</td><td>45.69</td></tr>
<tr><td>4</td><td>Tinnitus</td><td>76.58</td><td>76.58</td><td>Male</td><td>Male</td><td>Tertiary</td><td>Tertiary</td><td>3.2</td><td>3.2</td><td>9.08</td><td>9.08</td><td>15.06</td><td>15.06</td></tr>
<tr><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td></tr>
<tr><td>120</td><td>Tinnitus</td><td>79.81</td><td>79.81</td><td>Female</td><td>Female</td><td>Tertiary</td><td>Tertiary</td><td>1.77</td><td>1.77</td><td>9.92</td><td>9.92</td><td>27.66</td><td>27.66</td></tr>
<tr><td>121</td><td>Tinnitus</td><td>77.26</td><td>77.26</td><td>Female</td><td>Female</td><td>Secondary</td><td>Secondary</td><td>2.82</td><td>2.82</td><td>6.75</td><td>6.75</td><td>4.67</td><td>4.67</td></tr>
<tr><td>122</td><td>Non-Tinnitus</td><td>60.73</td><td>60.73</td><td>Male</td><td>Male</td><td>Tertiary</td><td>Tertiary</td><td>4.24</td><td>4.24</td><td>7.08</td><td>7.08</td><td>0</td><td>(not drawn)</td></tr>
<tr><td>123</td><td>Non-Tinnitus</td><td>77.05</td><td>77.05</td><td>Male</td><td>Male</td><td>Secondary</td><td>Secondary</td><td>3.3</td><td>3.3</td><td>7.95</td><td>7.95</td><td>0</td><td>(not drawn)</td></tr>
<tr><td>124</td><td>Non-Tinnitus</td><td>65.9</td><td>65.9</td><td>Male</td><td>Male</td><td>Secondary</td><td>Secondary</td><td>4.66</td><td>4.66</td><td>9.48</td><td>9.48</td><td>0</td><td>(not drawn)</td></tr>
<tr><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td><td>&#8942;</td></tr>
<tr><td>240</td><td>Non-Tinnitus</td><td>70.95</td><td>70.95</td><td>Male</td><td>Male</td><td>No Formal</td><td>No Formal</td><td>2.12</td><td>2.12</td><td>8.19</td><td>8.19</td><td>0</td><td>(not drawn)</td></tr>
<tr><td>241</td><td>Non-Tinnitus</td><td>81.59</td><td>81.59</td><td>Male</td><td>Male</td><td>Secondary</td><td>Secondary</td><td>3.3</td><td>3.3</td><td>8.05</td><td>8.05</td><td>0</td><td>(not drawn)</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Table 1 and Table 2 print the generator's parameters, not the file's statistics.** In the
   file, tinnitus Age is 71.82 ± 6.05 (Table 1: 72.34 ± 6.54) and non-tinnitus Age 70.80 ± 5.92
   (70.21 ± 5.87); Mini-Cog is 3.04 ± 1.10 and 3.60 ± 1.15 (Table 2: 2.87 ± 1.14 and
   3.52 ± 1.06); SPMSQ is 7.13 ± 1.42 and 8.09 ± 1.07 (6.95 ± 1.42 and 8.02 ± 1.18).
2. **Table 1's counts are the choice probabilities, not the file's counts.** 3 of the 24 group
   counts equal the file's (non-tinnitus male 58 and female 62, tinnitus stroke 10). For example,
   tinnitus males are 54 in the file and 64 in Table 1; tinnitus diabetes 49 against 36.
3. **Table 1 reports a variable the file does not have.** "Hearing Aid Use—Yes" (28 and 14) has
   no column in the file, nor do the CNS-active medication, smoking and alcohol variables of the
   logistic regression (Section 3, Figure 2).
4. **Table 2 subgroups differ in size and means.** The file has 102 subjective and 18 objective
   tinnitus rows (Table 2: n = 100 and 20), 49 unilateral and 71 bilateral (n = 50 and 70). In
   the file, bilateral Mini-Cog is 3.02 ± 1.15 (Table 2: 2.68 ± 1.15). t-tests on the file give
   p = 0.276-0.781 for the four subgroup comparisons, where Table 2 prints 0.022-0.045.
5. **Table 3 is not computed from the file.** In the file, VAS 0-3, 4-6 and 7-10 hold 40, 34 and
   46 tinnitus rows (Table 3: 30, 50, 40), with mean THI 41.92, 46.29 and 48.71 (Table 3: 18.25,
   42.10, 68.45). THI and VAS are drawn independently, so the file shows no rise of THI with VAS
   or with duration (duration groups: 45.22, 46.60, 46.52, 44.40; Table 3: 22.40 to 64.90).
6. **Age: the paper's own p-value does not follow from its own summary.** From Table 1's means and
   SDs, a two-sample t-test gives t = 2.66, p = 0.008; the paper prints p = 0.034 and d = 0.34.
   The file gives d = 0.17, p = 0.186.
7. **Values outside the instruments' ranges and scoring.** 239 of 240 Mini_Cog values are not
   whole numbers and 18 are above 5 (maximum 6.68), although the Mini-Cog is scored 0-5 in whole
   points (2.4.1). 237 of 240 SPMSQ values are not whole numbers and 3 are above 10. All 120 THI
   scores have two decimals. 8 participants are younger than 60 (minimum 53.06), although the
   inclusion criterion is "age 60 years or older" (2.3).
8. **Seed control.** The same recipe with seeds 0-100, 1234, 12345, 2024 and 2025 reproduces at
   most 1,326 of 3,240 cells (seed 69), from category and 0/1 cells that agree by chance; seed 42
   reproduces 3,240.
9. **File and record dates.** The workbook's properties give created and modified
   2025-07-18T06:20:34Z, Application "Microsoft Excel", AppVersion 12.0000, and an empty author.
   Zenodo's API gives the record's creation as 2025-07-18T06:50:08 UTC; the article's history
   gives received 21 July 2025, accepted 12 August 2025.

### Peer review

The journal's review-report page (https://www.mdpi.com/2076-3425/15/8/869/review_report) had no
published reports when checked; MDPI publishes them only when the authors opt in.

## Figures

The file's values are not plotted directly in the paper. Figure 1 shows multivariate regression
coefficients and Figure 2 adjusted odds ratios; Figure 2's model includes CNS-active medication,
hearing-aid use, smoking and alcohol, which are not in the file, so neither figure can be
recomputed from the file and there is no overlay.

## Earlier versions

A Europe PMC search for the two authors found no earlier version (preprint, thesis or conference
paper) of this study.

## Not explained

- **THI parameters.** The THI column is drawn with mean 42 and SD 20. These numbers are not in
  the paper; Table 3 prints only subgroup THI means.
- **Constant cells.** The 600 tinnitus-column cells of the non-tinnitus rows hold "None" and 0;
  whether they were written by the same program cannot be tested.
- Nothing else is unexplained: every varying cell of the sheet is reproduced.

## Open checks

- Whether the Zenodo record held other versions or files before its 2026-12-27 modification
  (the API on 2026-12-29 lists no public files).
- Whether the regression results of Figures 1 and 2 can be obtained from any version of the data.

## Status

- Found with `rngdetect` version 0.6.1 (screen of the data file from the paper's Zenodo record,
  2026-12-29). The file was screened after a public post on X by @nikete had reported a NumPy
  seed-42 match in it; the replay here was made independently.
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## Related reproductions

- [Frontiers-in-Neurology-2025-PMC11834867-10.3389--fneur.2025.1524324-pppd-vrt-dizziness](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Neurology-2025-PMC11834867-10.3389--fneur.2025.1524324-pppd-vrt-dizziness):
  Alahmari K. A., Alshehri S. "Evaluating the efficacy of vestibular rehabilitation therapy on
  quality of life in persistent postural-perceptual dizziness: the role of anxiety and depression
  in treatment outcomes." *Frontiers in Neurology* 2025; 16: 1524324. Shared author: Sarah
  Alshehri (Otology and Neurotology / Otolaryngology, Department of Surgery, College of Medicine,
  King Khalid University, in both papers). Its supplementary workbook is reproduced by the same
  kind of program: `np.random.seed(42)`, normal draws with the paper's Table 1 means and SDs, and
  `choice()` with the paper's percentages.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- The screen matched the seven normal blocks at these positions of the NumPy legacy normal
  stream (`numpy_legacy:normal:even`, seed 42, counted in normal draws as the screen indexes
  them): tinnitus Age 0-119, Mini_Cog 864-983, SPMSQ 984-1103, THI 1394-1513; non-tinnitus Age
  1576-1695, Mini_Cog 2468-2587, SPMSQ 2588-2707. The gaps are taken by the `choice()` and
  `randint()` calls in between, which consume the same Mersenne Twister state; the program above
  reproduces them without any skipped draws.
- `choice(..., p=...)` draws one uniform double per value and looks it up in the cumulative
  probabilities. `randint(0, 11)` uses masked rejection on 32-bit words.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | sheet Sheet1, column 'Age' | `np.random.seed(42)`, then `np.random.normal(72.34, 6.54, 120)` | — | 0–119 | 120 of 120 |
| F1B2 | sheet Sheet1, column 'Age' | `np.random.seed(42)`, then `np.random.normal(70.21, 5.87, 1696)` | — | 1576–1695 | 120 of 120 |
| F1B3 | sheet Sheet1, column 'Mini_Cog' | `np.random.seed(42)`, then `np.random.normal(2.87, 1.14, 984)` | — | 864–983 | 120 of 120 |
| F1B4 | sheet Sheet1, column 'Mini_Cog' | `np.random.seed(42)`, then `np.random.normal(3.52, 1.06, 2588)` | — | 2468–2587 | 120 of 120 |
| F1B5 | sheet Sheet1, column 'SPMSQ' | `np.random.seed(42)`, then `np.random.normal(6.95, 1.42, 1104)` | — | 984–1103 | 120 of 120 |
| F1B6 | sheet Sheet1, column 'SPMSQ' | `np.random.seed(42)`, then `np.random.normal(8.02, 1.18, 2708)` | — | 2588–2707 | 120 of 120 |
| F1B7 | sheet Sheet1, column 'THI_Score' | `np.random.seed(42)`, then `np.random.normal(42, 20, 1514)` | — | 1394–1513 | 120 of 120 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `Tinnitus_Cognitive_Function_Raw_Data.csv` | transcription of Sheet1 of the Zenodo file, with `sheet_row` |
| `replay.py` | regenerates the sheet from `RandomState(42)` and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated and diff for every cell |
| `checks.py` | the supporting observations: file statistics against Tables 1-3, ranges, seed control |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "Deanship of Scientific Research, King Khalid University: grant number: RGP.2/734/46."
