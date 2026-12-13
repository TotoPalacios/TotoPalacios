<div align="center">

<img src="./header.svg" width="100%" alt="Octavio Palacios Header" />

<br />

**Quantitative Risk & Credit Modeling | FP&A & Corporate Finance | Former PwC Tax Analyst**
<br />
*Business Administration @ UBA | Buenos Aires, Argentina*

<br />

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Octavio%20Palacios-111111?style=flat-square&logo=linkedin&logoColor=E2211C)](https://www.linkedin.com/in/palaciosoctavio/)
[![GitHub](https://img.shields.io/badge/GitHub-TotoPalacios-111111?style=flat-square&logo=github&logoColor=FFFFFF)](https://github.com/TotoPalacios)
[![Flagship](https://img.shields.io/badge/Flagship-CECL%20%26%20IFRS%209%20Stress%20Engine-E2211C?style=flat-square&logo=python&logoColor=FFFFFF)](https://github.com/TotoPalacios/cecl-macro-stress-engine)

</div>

---

### About Me

Quantitative finance and analytics practitioner pursuing a **Bachelor's in Business Administration** at the **University of Buenos Aires (UBA)**, with prior experience at **PwC Argentina** in US Asset & Wealth Management Tax (US GAAP trial balance reconciliations, federal/state filings, and Alteryx/Excel workflow automation).

I build reproducible, production-structured financial modeling engines in **Python** and **SQL / DuckDB** - connecting granular loan-level and transactional data to macroeconomic stress testing, regulatory loss provisioning (US GAAP CECL & IFRS 9), credit underwriting economics, and executive CFO / Risk decision simulators. Outside of finance and quantitative modeling, I am an active chess player.

---

### Core Focus

- **Credit Risk & Provisioning:** US GAAP CECL (ASC 326), IFRS 9 staging & SICR Markov transitions, PIT PD / downturn LGD / EAD term structures, monotonic WoE scorecards, and vintage roll-rate analytics.
- **Macro Stress Testing & Bank FP&A:** Quarterly ACL roll-forwards, NII / NIM repricing, PPNR and Basel III CET1 capital sensitivity, breakeven APR pricing, and portfolio unit economics.
- **Model Risk Management (MRM) & Validation:** SR 26-2-inspired out-of-time (OOT) holdout backtesting, econometric residual & collinearity diagnostics, Tornado sensitivity analysis, and statistical anomaly detection.
- **Corporate Finance & BI Automation:** DuckDB/Parquet analytical pipelines, US GAAP reconciliations, Power BI and Streamlit executive dashboards, and Alteryx/Excel ETL automation.

---

### Featured Projects

#### 1. [CECL & IFRS 9 Macroeconomic Stress Testing Engine](https://github.com/TotoPalacios/cecl-macro-stress-engine) - *Flagship*

`Python 3.13` `DuckDB` `PyArrow` `statsmodels` `SciPy` `scikit-learn` `Streamlit` `Plotly` `pytest (28 tests)`

End-to-end **US GAAP CECL (ASC 326)** and **IFRS 9** macroeconomic stress testing, provisioning, P&L / capital impact, and MRM validation engine calibrated on a 5,000-loan (`$255.02M` drawn balance) multi-segment synthetic portfolio (`Consumer Unsecured`, `Auto`, `SME Commercial`).

- **Multi-Segment Loan Tape & Econometric Satellites:** DuckDB/Parquet portfolio store paired with 9 segment-by-target logit-OLS macro satellite models (`statsmodels`) linking unemployment, unemployment YoY velocity, Fed Funds policy rate, and CPI inflation to PIT PD, downturn LGD, and cure rates.
- **Credit Term Structures & IFRS 9 Markov Transitions:** Vectorized PIT PD curves (vintage seasoning, rating cyclical betas, ASC 326 straight-line R&S reversion), downturn collateral LGD haircuts, EAD schedules (level-payment amortization, rate-sensitive CPR prepayments, macro/stage-sensitive revolving CCFs), and 3x3 stochastic IFRS 9 Stage 1/2/3 migration quantifying the SICR cliff effect vs. Day-1 CECL lifetime reserves.
- **ACL Roll-Forward, P&L & Basel III CET1 Sensitivity:** Projects reconciled quarterly ACL roll-forwards (`Beginning ACL + Provision - Gross Charge-Offs + Recoveries = Ending ACL`), floating/fixed asset repricing, deposit-beta funding costs, Stage 3 non-accrual drag, NIM, PPNR, ROA, and CET1 capital trajectories against the 7.0% Basel III minimum + CCB benchmark (12Q probability-weighted CECL ECL of `$13.75M` / 5.39% coverage vs. IFRS 9 `$12.54M` / 4.92%).
- **SR 26-2 MRM Validation & Tornado Sensitivity:** Chronological 44Q train / 16Q OOT holdout backtesting, deployed OLS diagnostics (Durbin-Watson, VIF, Jarque-Bera, Breusch-Pagan) with automated RAG gates (**9/9 PASS**), and One-at-a-Time (OAT) Tornado sensitivity across 6 macro, credit, behavioral, and funding shocks.
- **CARP Dark-Mode CFO / Risk Simulator:** Cached 4-tab Streamlit + Plotly application with interactive macro shock overlays, segment attribution waterfalls, validation scorecards, and one-click CSV/Parquet report exports.

---

#### 2. [Credit Vintage Risk & Unit Economics Engine](https://github.com/TotoPalacios/credit-vintage-risk-engine)

`Python` `DuckDB` `SQL` `scikit-learn` `Streamlit` `Plotly` `pytest`

End-to-end consumer credit risk warehouse, monotonic WoE logistic scorecard, and risk-based pricing simulator built on the Home Credit dataset.

- **Loan Tape & Vintage Marts:** SQL/DuckDB warehouse reconstructing **9.59M monthly snapshots** across **896,019 closed-end loans** (up to MOB 36) with right-censored vintage default/loss curves and attrition-aware Markov delinquency transition matrices.
- **Monotonic WoE Scorecard & Calibration:** Explainable logistic scorecard trained on **278,220 applications** using monotonic WoE/IV filtering (`IV >= 0.02`) and multicollinearity pruning (`VIF <= 5.0`), achieving strong holdout calibration (**Brier: 0.0707**, **slope: 1.0314**, realized default scaling monotonically from **1.64%** in D1 to **26.16%** in D10).
- **Unit Economics & Policy Simulator:** Empirical EAD/LGD estimation, survival-adjusted interest income, exact breakeven APR (**11.7%** in D1 to **25.7%** in D10), and an interactive dark-mode Streamlit simulator modeling approval cutoffs, flat vs. risk-based pricing, take-up elasticity, and adverse selection.

---

#### 3. [Chess Fair-Play Anomaly Detection](https://github.com/TotoPalacios/chess-fraud-detection)

`Python 3.13` `DuckDB` `PyArrow` `scikit-learn` `Stockfish` `Plotly` `Tkinter` `pytest (42 tests)`

End-to-end quantitative fair-play analytics and anomaly detection engine evaluating Lichess Blitz and Rapid games through parallel multi-core Stockfish evaluations, Win Probability Loss modeling, robust move-clock telemetry, and player-grouped calibrated ML classification.

- **Parallel Stockfish MultiPV=2 & Win Probability Modeling:** Modular `chess_fairplay` core package running deterministic multi-core `ProcessPoolExecutor` Stockfish workers (`40,000` nodes, `MultiPV=2`, incremental PGN caching) to extract Lichess logistic Win Probability Loss, filtering out opening theory (`ply <= 16`), decided positions (`|best_cp| > 350`), and forced moves (`MultiPV` gap > 200 CP or single legal move).
- **6-Bracket Out-of-Sample Baselines & Robust Pacing:** Calibrated across 6 expanded Elo brackets (`<1200` to `2400+`) on out-of-sample Lichess games with dedicated critical-position benchmarks and scramble-excluded (`clock >= 30s`) pacing features: discrete-endpoint winsorized CV, IQR dispersion, fast-recapture rate, and Spearman position-complexity vs. move-time correlation.
- **Player-Grouped Calibrated ML Classification & Temporal Self-Baselines:** Pairs order-statistic-adjusted cross-sectional Z-scores and Median/MAD personal historical self-baselines with `StratifiedGroupKFold` Platt-calibrated `HistGradientBoosting` and `LogisticRegression` models in DuckDB/`scikit-learn`, improving out-of-fold discrimination from **0.6436** heuristic ROC-AUC to **0.8827 OOF ROC-AUC** (**0.7957 OOF PR-AUC**, **0.1363 Brier**, **0.0%** `HIGH_RISK` control FPR).
- **Interactive Analytics & Desktop Inspector:** Delivered via a standalone offline Plotly HTML dashboard (synchronized cross-chart filtering, cohort diagnostics, SHA-256 PII masking) and a cross-platform Tkinter desktop lookup tool backed by a **42-test `pytest` suite**.

---

#### 4. [Seller Financial Insights (Olist E-Commerce)](https://github.com/TotoPalacios/seller-financial-insights)

`Python` `DuckDB` `SQL` `Power BI`

Commercial and financial analytics pipeline on the Brazilian E-Commerce Public Dataset (Olist), evaluating merchant concentration, cash-conversion dynamics, and fintech lending opportunities.

- **GMV Concentration & Seller Cohort Analysis:** DuckDB SQL pipeline producing 6 analytical marts (Pareto, recurrence, segmentation, monthly trends), showing **82.29% of GMV** concentrated in the top 20% of sellers (533 sellers generating 80% of volume; median GMV `BRL 846` vs. mean `BRL 4,451`; 5.41 avg. active months).
- **Payments & Working Capital Diagnostics:** Quantifies payment-mix dominance (**78.46% credit card**, **17.96% bank slip**) inside a 3-page Power BI executive dashboard to frame receivables anticipation and merchant working-capital financing segments.

---

### Tech Stack

| Domain | Tools & Technologies |
| :--- | :--- |
| **Core Quant & Programming** | Python 3.13 (`NumPy`, `Pandas`, `SciPy`), SQL, R (Basic) |
| **Econometrics & Risk Modeling** | `statsmodels`, `scikit-learn` (WoE/IV scorecards, logit-OLS, Markov chains, OOT backtesting) |
| **Data & Analytical Warehousing** | DuckDB, PyArrow / Parquet, SQL window & cohort modeling |
| **BI & Executive Simulators** | Streamlit, Plotly, Power BI, Tableau Public |
| **Finance, ETL & Engineering** | Microsoft Excel, Alteryx Designer, Git / GitHub, `pytest`, `Ruff`, Jupyter, LaTeX |

---

### Experience & Education

- **PwC Argentina** - *Tax Analyst / Acting Senior, US Asset & Wealth Management Tax* (`Jan 2023 - Oct 2024`)
  - Prepared and reviewed US federal and state tax filings for Asset & Wealth Management funds, reconciled trial balances under US GAAP, and automated recurring reporting and ETL workflows using Alteryx and Excel.
- **University of Buenos Aires (UBA)** - *Bachelor's in Business Administration* (In Progress)
- **Certifications:** Alteryx Designer Core Certified | SQL for Data Science (Coursera)

---

<div align="center">

Open to opportunities in **Quantitative Risk**, **Credit Modeling**, **FP&A**, and **Corporate Finance**.

<br />

[![LinkedIn](https://img.shields.io/badge/Connect%20on%20LinkedIn-Octavio%20Palacios-111111?style=flat-square&logo=linkedin&logoColor=E2211C)](https://www.linkedin.com/in/palaciosoctavio/)
[![GitHub](https://img.shields.io/badge/Explore%20Repositories-TotoPalacios-111111?style=flat-square&logo=github&logoColor=FFFFFF)](https://github.com/TotoPalacios?tab=repositories)

</div>
