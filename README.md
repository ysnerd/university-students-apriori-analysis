# University students’ psychosocial, academic, and social indicators: Apriori analysis

[English](README.md) · [Türkçe](README_TR.md)

This repository contains the Python implementation and archived aggregate results accompanying the article *Analysis of Relational Patterns Among University Students’ Psychosocial, Academic, and Social Indicators Using the Apriori Algorithm* (Turkish: *Üniversite Öğrencilerinin Psikososyal, Akademik ve Sosyal Göstergeleri Arasındaki İlişkisel Örüntülerin Apriori Algoritması ile Analizi*).

The study examines how survey measurement structure, category prevalence, and analytical thresholds shape exploratory association rules. The repository supports reproduction and inspection of the analyses; it does not provide a clinical classification or a predictive model. File names and most output column names are retained in Turkish to facilitate comparison with the article.

## 1. Data availability and ethical considerations

The analysis uses version 2 of the following dataset:

Rahman, A. T., & Aziz, M. A. I. (2024). *Dataset for Analyzing University Students’ Behaviour* (Version 2). Mendeley Data. https://doi.org/10.17632/5ny7cth7vw.2 (CC BY 4.0).

The original Excel workbook contains 351 records and 53 columns. It is not redistributed in this repository. Obtain the workbook from the version-specific dataset page and retain it unchanged in a private local directory. The default input path is `data/original.xlsx`; an alternative path can be specified with `--data`.

The expected SHA-256 of the workbook used for the archived analysis is:

```text
0543856b32f0dddfe0f16abf695890e750d8d77ca15f1243415a582d4478fe9c
```

The full analysis checks the input against this checksum. The dataset contains sensitive survey responses; ethical approval, informed consent, and anonymization procedures for the original data collection could not be verified. A record with an invalid sibling-count entry is excluded from the main analysis without reproducing the original value. The record is included only in the designated sensitivity analysis, which omits the sibling-count and CGPA variables. No raw participant records are included in the archived results. Please keep the workbook, participant-level diagnostics, and temporary files local and do not redistribute them.

## 2. Installation

Python 3.11 or 3.12 can be used; the full analysis and CSV comparison were also verified with Python 3.13.5. The six direct Python dependencies are pinned in [`requirements.txt`](requirements.txt). Open a terminal in the repository's root directory.

**Windows (PowerShell)**

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS / Linux**

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

If using Python 3.12, substitute the corresponding interpreter in the environment-creation command. The virtual environment is not included in the repository.

## 3. Reproducing the analyses

Use the following commands with the path to the original workbook. The full run executes preprocessing, main and restricted association-rule analyses, sensitivity analyses, both 499-repetition permutations, the 3,000-resample bootstrap, conditional Fisher tests, supplementary Mann–Whitney comparisons, and figure generation.

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\python.exe run_all.py --data "C:\private\original.xlsx"
```

**macOS / Linux**

```bash
.venv/bin/python run_all.py --data "$HOME/private/original.xlsx"
```

To perform a shorter run, append `--quick`. This skips the two permutation simulations and bootstrap resampling but retains the observed candidate-count calculation and other non-resampling analyses. The full command is required to reproduce all reported analyses. The script writes outputs to `results/primary/`, `results/supplementary/`, and `results/figures/` by default. Use `--output` to choose a separate directory. These generated subdirectories are replaced on each run; do not store unrelated files there. The archived results in the repository root remain unchanged.

For a description of command-line arguments, run `python run_all.py --help` using the environment's interpreter. The notebook in `scripts/` is provided for inspection; `run_all.py` is the recommended entry point.

## 4. Archived results and verification

The aggregate CSVs can be inspected without obtaining the original workbook. After installing the dependencies, run:

```bash
python verify_archive.py
```

Use the virtual environment's Python interpreter (e.g., `.venv/bin/python` on macOS/Linux or `.\.venv\Scripts\python.exe` on Windows). The script verifies the SHA-256 manifest, rule counts, support/confidence/lift arithmetic, rule-set intersections, permutation summaries, conditional Fisher tests, selected bootstrap metadata, lift feasibility, and supplementary comparison adjustments. These checks assess consistency of archived outputs, not reproduction from participant-level responses.

To compare generated CSV files with their archived counterparts, run the following after the analysis:

```bash
python verify_archive.py --results results
```

This comparison uses numerical tolerances and reports archived CSVs not produced by the selected run. It does not compare binary figure files or require the bootstrap replicates themselves to be archived. [`ARCHIVE_SHA256.txt`](ARCHIVE_SHA256.txt) records file-level checksums for the distributed snapshot.

### Expected results

| Analysis | Expected result |
|---|---:|
| Main exploratory analysis (49 variables, N = 328) | 7,036 rules |
| Same participants (47 variables, N = 328) | 6,973 rules |
| Alternative complete cases (47 variables, N = 342) | 7,144 rules |
| Reintroduced record (47 variables, N = 343) | 7,120 rules |
| Candidate comparisons / support-qualified candidates | 360,625 / 34,265 |
| Independent-variable permutation (499 repetitions) | Mean 0.1122 rules; maximum 3 |
| DASS-21 block permutation (499 repetitions), cross-domain rules | Observed 2,246; null mean 2,109.34; p = 0.092 |
| Four-way rule-set intersection / union | 6,762 / 7,413 (91.22%) |
| Restricted primary analysis | 0 rules |
| Fixed representative rules / bootstrap resamples per rule | 30 / 3,000 |
| Supplementary Mann–Whitney comparisons | 12; one adjusted p < 0.05 |

Primary thresholds: support ≥ 0.15, confidence ≥ 0.70, lift ≥ 1.40. Rules consist of one or two antecedent items and a single consequent. The exploratory pre-screen uses a support floor of 0.10 and excludes items with prevalence above 85%. Random seeds: `20261120` (independent permutation and bootstrap), `20261208` (block permutation).

### Repository layout and article crosswalk

| Location | Contents / article correspondence |
|---|---|
| `scripts/` | Preprocessing, coding, Apriori mining, permutation, bootstrap, Fisher tests, supplementary comparisons, overlap, and figure scripts |
| `primary/01_*`–`04_*` | Data audit, category frequencies, Appendix Table A1, internal consistency |
| `primary/06_A_ana_esik_tum_kurallar.csv` | Complete main-analysis rule list and statistics |
| `primary/07_A_Tablo4_psikososyal.csv` | Table 5: representative psychosocial rules |
| `primary/08_A_Tablo5_akademik_sosyal.csv` | Table 6: representative academic and social rules |
| `primary/09_A_Tablo6_aile_yasam.csv` | Table 7: representative family and living-condition rules |
| `primary/11_*`–`13_*` | Exploratory threshold sensitivity, alternative sample, comparison-family sizes (including Table B4) |
| `primary/14_*`–`17_*`, `21_*`, `22_*` | Restricted rules, threshold sensitivity (Table 8), comparison families, alternative score categories and predictors |
| `primary/19_*`, `20_*` | Representative-rule selection criteria and aggregate coding audit |
| `supplementary/Tablo_3_Kural_Olanaklari.csv` | Table 3: candidate, support-qualified, and accepted counts and rates |
| `supplementary/Tablo_9_Lift_Esik_Uygunlugu.csv` | Table 9: score-category prevalence, lift ceilings, and feasibility |
| `supplementary/Tablo_B2_30_Kural_Bootstrap.csv` | Table B2: fixed-rule bootstrap intervals |
| `supplementary/Tablo_B3_DASS21_12_Karsilastirma.csv` | Table B3: supplementary comparisons of uncategorized scores |
| `supplementary/*Permutasyon*.csv` | Table B5: both null distributions, repetition counts and summaries |
| `supplementary/Tablo_B6_Fisher_Bilesenleri.csv` | Table B6: separate conditional Fisher tests and confidence differences |
| `supplementary/Kurallar_[A–D]_*.csv` | Complete threshold-qualified directed rule lists for the four analytical conditions |
| `supplementary/Kural_Kumesi_Ortusme_Ozeti.csv`, `Tum_Analizler_Ortusme.csv` | Table B7: pairwise and four-way rule overlap |
| `supplementary/Degisken_Bazinda_Eksik_Veri_N350.csv` | Variable-level missingness summary (aggregate) |
| `figures/` | Figure 1 (PNG and SVG) |

In `primary/11_A_duyarlilik_esikleri.csv`, the cross-domain columns with `psikososyal_sonuclu` refer only to rules with a psychosocial consequent (2,238 at the primary thresholds); the complete cross-domain class includes 2,246 rules in both directions (Table 3).

The older Table 4–6 file names are retained for compatibility; their current article counterparts are Tables 5–7. In Table B5, the three rule groups invariant under block permutation are shown with a dash in the article; the archived CSV records their mechanically computed Monte Carlo value of 1.0.

## 5. Interpretation and limitations

The association rules describe recorded survey responses. They do not establish causality, independent psychological constructs, or clinical diagnoses. Score categories are operational numerical intervals; the original DASS-21 administration conditions are not sufficiently documented. Candidate counts and representative rules depend on observed data. Bonferroni adjustments do not establish post-selection family-wise error control, and fixed-rule bootstrap intervals do not incorporate rule-selection uncertainty. The permutation analyses address different null conditions; neither supplies independent-sample validation. Supplementary Mann–Whitney comparisons address a different analytical question and do not isolate the effect of categorization.

## 6. Citation and versioning

Erdurak, Y. (2026). *University students’ psychosocial, academic, and social indicators: Apriori analysis scripts*. GitHub. https://github.com/ysnerd/university-students-apriori-analysis

To support reproducibility, citations should identify the specific release or full commit identifier corresponding to the files used in the analyses, rather than only the repository's default branch. The original dataset should also be cited separately using the version-specific DOI provided above. The CC BY 4.0 licence applies only to the dataset. No separate software licence is specified for this repository.
