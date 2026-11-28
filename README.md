# Olympic Medal Prediction — 2025 MCM Problem C

Forecasting the 2028 Los Angeles Olympic medal table from 128 years of historical results, using ARIMA, LSTM-Attention, Random Forest and XGBoost.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-data%20analysis-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-gradient%20boosting-006400)
![LSTM](https://img.shields.io/badge/LSTM-Attention-FF6F00)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## Overview

This repository is a cleaned, portfolio-ready snapshot of our team's entry to the **2025 MCM (Mathematical Contest in Modeling) Problem C: "Models for Olympic Medal Tables"**.

The task was not just to rank countries. The problem asks for a model that:

1. counts medals per country for both gold and total, with an estimate of predictive uncertainty and a measure of model performance;
2. projects the full 2028 Los Angeles medal table, with prediction intervals, and identifies which countries should improve or decline against 2024;
3. covers countries that have never won a medal and estimates how many will win their first one next cycle, with odds;
4. relates the number and type of events to medal outcomes, and asks which sports matter most to which countries and how a host's event selections shift results;
5. tests for a "great coach" effect, in the spirit of Lang Ping and Béla Károlyi, and estimates its size for three sports.

Our answer combines long-horizon time-series extrapolation with short-horizon machine learning on participation and athlete-composition features, then reconciles the two into a single 2028 table.

## Research question

> Given every Summer Olympics medal table from 1896 to 2024, the host of each Games, and the event programme, build a medal-count model per country and use it to forecast the 2028 Los Angeles medal table with uncertainty, identify first-time medallists, and assess the host and coach effects.

## Data

| Item | Detail |
|---|---|
| Source | COMAP 2025 MCM Problem C data package (`2025_Problem_C_Data.zip`), also mirrored on Kaggle |
| Native files | `summerOly_athletes.csv` (22 MB, athlete-level), `summerOly_medal_counts.csv`, `summerOly_hosts.csv`, `summerOly_programs.csv`, `data_dictionary.csv` |
| Redistributed here | `data/cleaned_medal_data.csv` and `data/processed_medal_data.csv` only — 1,435 country-edition rows each, 1896–2024 |
| Coverage | 30 Summer Games editions, 210 National Olympic Committees, 17,878 medals |

**Why the original file is not included.** The athlete-level `summerOly_athletes.csv` is 22 MB (22.3 MB on disk) and is the provider's data, not ours, so it is not redistributed. The two CSVs kept in `data/` are our own cleaned and aggregated derivatives (about 80 KB total) and contain no individual athlete records. The 20 MB `figure_data/` intermediate directory was also left out.

**Usage terms.** Medal tables as recorded by the International Olympic Committee are factual data and are not copyrightable in most jurisdictions, but the compiled dataset is distributed by COMAP for educational, non-commercial use, and the problem statement explicitly notes that the source material is referenced from the IOC and is not endorsed by it. If you reuse this data, attribute COMAP / the IOC and check COMAP's terms before any commercial use. This repository's MIT licence covers **our code and documentation only**, not the underlying data.

## Method

### Feature pipeline

Country names are harmonised across editions (Soviet Union, East Germany, West Germany, Unified Team, ROC and similar historical entities are mapped to a consistent NOC), missing editions are treated as non-participation rather than zero medals, and each country-edition is described by six features:

| Feature | Meaning |
|---|---|
| `x1` | host flag |
| `x2` | geographic region code |
| `x3` | number of Summer Games attended |
| `x4` | delegation size |
| `x5` | first-time Olympians (rookies) |
| `x6` | returning Olympians (veterans) |

The veteran/rookie split comes from diffing athlete rosters between consecutive Games (`src/preprocessing/选手的参赛经验.py`). Because athlete composition can be projected further ahead than medal counts, the 2028 feature table becomes the bridge between the historical record and the forecast.

### Models

| Model | Script | Role |
|---|---|---|
| **ARIMA(1,1,1)** | `src/models/ARIMA.py` | Per-country time-series baseline; ADF stationarity test, 95% confidence intervals, RMSE / R² on the last 10 observations |
| **LSTM-Attention** | `src/models/LSTM-Attention.py` | Scaling and three-Games sequence construction for the LSTM-Attention model; the BiLSTM + attention + multi-task network itself is specified in `docs/2025C.docx` |
| **Random Forest** | `src/models/RandomForest.py` | Projects the 2028 values of `x4`–`x6` from historical country-edition features |
| **XGBoost** | `src/models/XGboost.py` | Next-edition regression over the same six-feature panel, with a non-negativity constraint on outputs |
| **Linear regression + tiering** | `src/models/国家分组.py` | OLS baseline and country tiering (major / mid-tier / developing sporting nations) by historical medal quantiles |

### Reconciliation

`src/models/2028预测的金，总奖牌榜.py` assembles the per-country outputs into the final gold and total medal table and plots the top-25 comparison shown in `figures/03_2028_gold_vs_total.png`.

## Key findings

### 2028 Los Angeles projection

The final table in `results/2028_medal_table_final.xlsx` covers **91 countries projected to win at least one medal**, of which **60 are projected to win at least one gold**.

| Rank (total) | Country | Total | Gold |
|---:|---|---:|---:|
| 1 | United States | 138 | 39 |
| 2 | China | 86 | 42 |
| 3 | Great Britain | 59 | 16 |
| 4 | France | 52.2 | 17 |
| 5 | Australia | 50.0 | 19 |
| 6 | Japan | 47 | 24 |
| 7 | Italy | 43 | 11 |
| 8 | Netherlands | 40.7 | 14 |
| 9 | Germany | 36.7 | 12 |
| 10 | South Korea | 34 | 15 |

Source: `results/2028_medal_table_final.xlsx`, columns `2028奖牌榜总计` and `金牌2028`. Non-integer values are unrounded model outputs, shown here to one decimal.

The headline result is a **split table**: the United States leads on total medals (138) while **China leads on golds (42 vs 39)**. Total and gold rankings disagree from the very top — the same tension visible in the 2024 Paris table that opens the problem statement, where the USA and China tied on 40 golds but the USA held a 35-medal lead in total (126 vs 91).

### Other findings

- **Medal counts are extremely concentrated.** Of the 210 NOCs in the processed panel, medals are projected for 91 and golds for 60. No 2028 medal is projected for the remaining NOCs.
- **Gold and total rank differently below the top two.** Great Britain is 3rd on total (59) but 6th on gold (16), while Japan is 6th on total (47) but 3rd on gold (24) — a gap of three places in each direction, driven by the different medal mix each country accumulates.
- **Sport-level dominance is stable over decades.** The per-sport panels (`figures/04`–`08`, and the analysis in `docs/sport_and_coach_analysis.docx`) show the United States leading athletics across most editions since 1900 and holding basketball almost continuously from 1964; China winning table tennis medals in nearly every edition since 1988; and the Soviet Union dominating gymnastics from 1952 to 1992. Strength in a small number of medal-dense sports, rather than broad strength, explains most of the top-10 table.
- **Roster turnover is modelled separately from medal counts.** `results/2028_athlete_forecast.xlsx` lists the projected delegation size, veteran count and rookie count for the 91 medallist countries, so the forecast can be read as a composition story (who is reloading, who is ageing out) rather than a single number.

## Figures

| File | What it shows |
|---|---|
| `figures/01_medal_heatmap_top20.png` | Total medals by country and edition, 1896–2024, top 20 countries |
| `figures/02_sports_eda_overview.png` | Sport diversity trend, gender participation by sport, medal success rates, PCA clustering of sports |
| `figures/03_2028_gold_vs_total.png` | **Headline result** — 2028 projected gold vs total medals, top 25 countries |
| `figures/04_athletics.png` | Athletics medals by country and year |
| `figures/05_basketball.png` | Basketball medals by country and year |
| `figures/06_gymnastics.png` | Gymnastics medals by country and year |
| `figures/07_table_tennis.png` | Table tennis medals by country and year |
| `figures/08_tennis.png` | Tennis medals by country and year |

![2028 projection](figures/03_2028_gold_vs_total.png)

## Limitations

**The models are participation-driven, not causally specified.** Every forecast is conditioned on host status, delegation size, roster turnover and geography. GDP, population, funding, qualification rules and political factors such as suspensions are all absent, so the 2028 numbers are conditional extrapolations of historical participation patterns rather than causal estimates. This matters most for countries whose trajectory is driven by something outside the feature set — a suspension, a boycott, a new event cluster, or a funding shock — and it is why the intervals should carry more weight than the point estimates.

Two further constraints worth stating plainly:

- **The pipeline is research-stage, not a packaged product.** The Random Forest and XGBoost stages project the 2028 *feature* table rather than the medal table directly, and `LSTM-Attention.py` stops at sequence construction; only the ARIMA stage fits a medal series end to end. Reproducing the final table means running the stages in order and reconciling them by hand.
- **Short series, no published error metrics.** With 30 Summer Games editions and many NOCs appearing in only a handful, the per-country time-series fits rest on very few points, and the outputs in `results/` carry no held-out scores. Treat the table as a structured prior, not a validated forecast.

## Repository structure

```
olympic-medal-prediction/
├── README.md
├── LICENSE
├── .gitignore
├── data/
│   ├── cleaned_medal_data.csv          # 1,435 rows, 1896–2024
│   └── processed_medal_data.csv        # 1,435 rows, 210 NOCs
├── results/
│   ├── 2028_medal_table_final.xlsx     # final gold + total projection (91 countries)
│   ├── 2028_athlete_forecast.xlsx      # projected delegation size, veterans, rookies
│   ├── 2028_model_inputs_LSTM_Attention.xlsx
│   ├── 2028_model_inputs_RandomForest.xlsx
│   └── 2028_model_inputs_XGBoost.xlsx
├── figures/                            # 8 curated figures
├── docs/
│   ├── 2025C.docx                      # methodology outline and report draft
│   └── sport_and_coach_analysis.docx   # per-sport and coach-effect analysis
└── src/
    ├── preprocessing/                  # 14 scripts — cleaning, merging, feature construction
    ├── eda/                            # 7 scripts — heatmaps, trend and sensitivity plots
    └── models/                         # 6 scripts — ARIMA, LSTM-Attention, RF, XGBoost, OLS
```

Script filenames are kept in the original Chinese so they remain traceable to the working project. `src/preprocessing/` covers name harmonisation, participation and host counts, athlete counts, the veteran/rookie split, geography codes and per-sport medal pivots. `src/eda/` covers the heatmaps, per-sport trend charts and the sensitivity analysis. `src/models/` holds the forecasting families plus the final table assembly.

## Getting started

```bash
git clone https://github.com/Empty-Imagination/olympic-medal-prediction.git
cd olympic-medal-prediction
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pandas numpy scikit-learn xgboost statsmodels matplotlib seaborn openpyxl tensorflow
```

The scripts were written as standalone analysis files and read their inputs with **paths relative to the working directory**, not from `data/`. To rerun one, place the files it expects in the current directory or edit the path at the top of the script:

```bash
cd src/models
python ARIMA.py            # expects processed_medal_data.csv in the working directory
```

Two caveats when reproducing:

- Several scripts depend on intermediate workbooks that are **not** in this repository (`111.xlsx`, `按年份来的国家_new.xlsx`, `中国和美国女排还有体操队.xlsx`, and the 22 MB athlete file). Those steps require the original COMAP package.
- The LSTM-Attention and XGBoost stages expect TensorFlow and XGBoost; the remaining scripts need only pandas, scikit-learn, statsmodels and matplotlib.

## References

1. COMAP, *2025 MCM Problem C: Models for Olympic Medal Tables*, https://www.comap.com
2. International Olympic Committee, Olympic medal tables, https://olympics.com
3. Dataset `2025_Problem_C_Data.zip`, distributed with the 2025 MCM problem set

## License

Code and documentation: MIT — see [LICENSE](LICENSE).
Data: see the note under [Data](#data); the MIT licence does not extend to the underlying Olympic records or the COMAP package.
