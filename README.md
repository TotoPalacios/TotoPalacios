<div align="center">

<img src="./assets/custom-banner.svg" width="100%" alt="Octavio Palacios — Data Analytics, Business Intelligence, Credit Risk & Commercial Finance" />

<br />

### Octavio Palacios — Data Analytics, Business Intelligence, Credit Risk & Commercial Finance

Former **PwC US Asset & Wealth Management Tax (Acting Senior)** combining US GAAP reconciliation rigor with production **Python**, **DuckDB/SQL**, and **BI** engineering.<br />
I build auditable credit risk engines, multi-currency FP&A variance & liquidity models, and executive decision simulators from raw transactional data to board-ready outputs.

<br />

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Octavio%20Palacios-0D1117?style=for-the-badge&logo=linkedin&logoColor=E2211C&labelColor=161B22)](https://www.linkedin.com/in/palaciosoctavio/)
[![Tableau Public](https://img.shields.io/badge/Tableau%20Public-Dashboards-0D1117?style=for-the-badge&logo=tableau&logoColor=FFFFFF&labelColor=E2211C)](https://public.tableau.com/app/profile/octavio.palacios)
[![Email](https://img.shields.io/badge/Email-palaciosoctavio%40outlook.com-0D1117?style=for-the-badge&logo=microsoftoutlook&logoColor=FFFFFF&labelColor=161B22)](mailto:palaciosoctavio@outlook.com)
[![Location](https://img.shields.io/badge/Location-Buenos%20Aires%2C%20AR-0D1117?style=for-the-badge&logo=googlemaps&logoColor=E2211C&labelColor=000000)](https://github.com/TotoPalacios)

</div>

<br />

<img src="./assets/carp-divider.svg" width="100%" alt="" />

## 01 · The Project Map

<div align="center">

<img src="./assets/project-map.svg" width="100%" alt="Octavio Palacios Analytical Ecosystem Project Map — 3 Technical Hubs connected to 5 Production Repositories" />

</div>

> **How the ecosystem connects:** Every repository follows one repeatable analytical architecture — **DuckDB/Parquet SQL warehousing** feeding **quantitative risk, econometric, or ML engines**, delivered through **executive BI dashboards and interactive simulators**. Credit provisioning (`cecl-macro-stress-engine`) shares PD/LGD/Markov foundations with consumer underwriting (`credit-vintage-risk-engine`) and US GAAP reconciliation/Tornado sensitivity patterns with corporate FP&A (`fpa-variance-cashflow-engine`), while commercial GMV & working-capital unit economics link FP&A directly to embedded fintech analytics (`seller-financial-insights`).

<br />

<img src="./assets/carp-divider.svg" width="100%" alt="" />

## 02 · Projects Up Close

### Flagship Quantitative Finance & FP&A Engines

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="100%">
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine">01 · CECL &amp; IFRS 9 Macroeconomic Stress Testing Engine</a>
        &nbsp;
        <img src="https://img.shields.io/badge/FLAGSHIP-E2211C?style=flat-square&logoColor=FFFFFF" alt="Flagship" />
        <img src="https://img.shields.io/badge/Credit%20Risk%20%26%20Capital-161B22?style=flat-square&logoColor=FFFFFF" alt="Credit Risk" />
        <img src="https://img.shields.io/badge/pytest-28%20passing-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="28 pytest" />
        <img src="https://img.shields.io/badge/MRM%20Gates-9%2F9%20PASS-000000?style=flat-square&logoColor=FFFFFF" alt="9/9 PASS" />
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <strong>Business Problem:</strong> Quantify dual-standard loan loss reserves (US GAAP CECL ASC 326 vs. IFRS 9 SICR cliff effect), reconcile quarterly Allowance for Credit Losses (ACL) roll-forwards, and stress-test bank P&amp;L and Basel III CET1 capital ratios under adverse macroeconomic paths.<br /><br />
        <strong>Architecture &amp; Stack:</strong> <code>Python 3.12+</code> · <code>DuckDB</code> · <code>PyArrow/Parquet</code> · <code>statsmodels</code> (9 segment-by-target logit-OLS macro satellites) · <code>SciPy</code> · <code>scikit-learn</code> · 3×3 stochastic IFRS 9 Markov stage transitions · SR 26-2-inspired OOT validation &amp; OAT Tornado suite · 4-tab <code>Streamlit</code> + <code>Plotly</code> CFO/Risk simulator · <code>ruff</code>.<br /><br />
        <strong>Key Findings &amp; Verified Metrics</strong> <em>(5,000-loan, $255.02M portfolio across Consumer Unsecured, Auto &amp; SME Commercial)</em>:
        <ul>
          <li><strong>Dual-Standard Provisioning Gap:</strong> 12Q probability-weighted CECL ECL of <strong>$13.75M (5.39%)</strong> vs. IFRS 9 <strong>$12.54M (4.92%)</strong>, isolating a <strong>+$2.89M</strong> IFRS 9 SICR cliff jump under Base/Adverse/Severe weights (50/35/15).</li>
          <li><strong>Capital &amp; P&amp;L Resilience:</strong> Reconciles <code>Beginning ACL + Provision - Charge-Offs + Recoveries = Ending ACL</code>; Severe stress compresses trough CET1 to <strong>6.07%</strong> (CECL) / <strong>5.32%</strong> (IFRS 9) vs. the 7.0% Basel III minimum + CCB benchmark.</li>
          <li><strong>Validation &amp; Sensitivity:</strong> <strong>9/9 PASS</strong> across all satellite diagnostic gates (16Q chronological OOT MAPE <code>0.92%-9.52%</code>, all macro VIFs <code>&lt; 5.0</code>); Peak Unemployment (+/-150 bps) drives a <strong>$9.20M</strong> weighted CECL swing and <strong>584.5 bps</strong> Severe CET1 swing.</li>
        </ul>
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine"><img src="https://img.shields.io/badge/View%20Repository-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="View Repository" /></a>
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine/blob/main/src/cecl_macro_stress_engine/validation.py"><img src="https://img.shields.io/badge/MRM%20Validation%20Suite-161B22?style=flat-square&logo=python&logoColor=FFFFFF" alt="Validation Suite" /></a>
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine/blob/main/src/cecl_macro_stress_engine/dashboard/app.py"><img src="https://img.shields.io/badge/Streamlit%20Simulator-0D1117?style=flat-square&logo=streamlit&logoColor=E2211C" alt="Streamlit App" /></a>
      </td>
    </tr>
  </tbody>
</table>

<br />

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="100%">
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow-engine">02 · FP&amp;A PVM+FX Variance Bridge &amp; Stochastic Cash Flow Engine</a>
        &nbsp;
        <img src="https://img.shields.io/badge/CORPORATE%20FP%26A-E2211C?style=flat-square&logoColor=FFFFFF" alt="Corporate FP&A" />
        <img src="https://img.shields.io/badge/Treasury%20%26%20Monte%20Carlo-161B22?style=flat-square&logoColor=FFFFFF" alt="Monte Carlo" />
        <img src="https://img.shields.io/badge/pytest-18%20passing-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="18 pytest" />
        <img src="https://img.shields.io/badge/Recon%20Tolerance-%3C1e--6-000000?style=flat-square&logoColor=FFFFFF" alt="Reconciliation" />
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <strong>Business Problem:</strong> Decompose multi-currency Budget vs. Actual revenue and gross profit variances into exact operational vs. FX effects while linking US GAAP 3-statement working capital (DSO/DPO) to driver-based forecasts and probabilistic liquidity risk.<br /><br />
        <strong>Architecture &amp; Stack:</strong> <code>Python 3.13</code> · <code>DuckDB</code> + <code>PyArrow/Parquet</code> (<code>FPAWarehouse</code> with 5 SQL views/marts) · <code>NumPy</code> · <code>Pandas</code> · <code>SciPy</code> (PSD Cholesky decomposition for 5-factor correlated shocks) · <code>Streamlit</code> · <code>Plotly</code> · <code>ruff</code>.<br /><br />
        <strong>Key Findings &amp; Verified Metrics</strong> <em>(24-month multi-region fintech/e-commerce model: US/USD, Brazil/BRL, Mexico/MXN across Marketplace, Payments &amp; Merchant Services)</em>:
        <ul>
          <li><strong>Exact PVM + FX Reconciliation:</strong> Bridges <strong>$422.12M</strong> Budget to <strong>$421.37M</strong> Actual (<code>-$0.58M</code> Volume, <code>+$2.57M</code> Mix, <code>-$0.72M</code> Price/Take-Rate, <code>-$2.03M</code> FX) with zero unexplained residual (<code>max error 1.19e-7 &lt; 1e-6</code>).</li>
          <li><strong>US GAAP 3-Statement Cash Roll-Forward:</strong> Enforces strict monthly &amp; quarterly accounting identities across 24M Actuals (<strong>$121.10M</strong> EBITDA, <strong>$74.13M</strong> FCF, <strong>$224.13M</strong> ending cash) and Base/Upside/Downside 18M scenarios (<strong>$225.09M</strong> to <strong>$328.72M</strong> ending cash).</li>
          <li><strong>5,000-Path Correlated Monte Carlo &amp; Tornado:</strong> Vectorized Cholesky simulation yields 18M ending-cash distribution of <strong>P10 $262.21M / P50 $284.62M / P90 $310.30M</strong> (<code>0.0%</code> negative-cash probability); top FCF Tornado levers are Take Rate (<strong>$22.89M</strong> spread), FX Shock (<strong>$19.07M</strong>), and Churn (<strong>$17.59M</strong>).</li>
        </ul>
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow-engine"><img src="https://img.shields.io/badge/View%20Repository-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="View Repository" /></a>
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow-engine/blob/main/src/fpa_engine/variance.py"><img src="https://img.shields.io/badge/PVM%2BFX%20Bridge-161B22?style=flat-square&logo=python&logoColor=FFFFFF" alt="Variance Bridge" /></a>
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow-engine/blob/main/src/fpa_engine/monte_carlo.py"><img src="https://img.shields.io/badge/Cholesky%20Monte%20Carlo-0D1117?style=flat-square&logo=scipy&logoColor=E2211C" alt="Monte Carlo" /></a>
      </td>
    </tr>
  </tbody>
</table>

### Specialized Credit Underwriting, Commercial BI & Anomaly ML

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="50%">
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine">03 · Credit Vintage Risk &amp; Unit Economics</a>
        <br />
        <img src="https://img.shields.io/badge/Credit%20Scoring-E2211C?style=flat-square&logoColor=FFFFFF" alt="Credit Scoring" />
        <img src="https://img.shields.io/badge/DuckDB%20%2B%20SQL-161B22?style=flat-square&logoColor=FFFFFF" alt="DuckDB" />
        <img src="https://img.shields.io/badge/pytest-6%20invariants-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="6 tests" />
      </th>
      <th align="left" width="50%">
        <a href="https://github.com/TotoPalacios/seller-financial-insights">04 · Seller Financial Insights (Olist)</a>
        <br />
        <img src="https://img.shields.io/badge/Commercial%20BI-E2211C?style=flat-square&logoColor=FFFFFF" alt="Commercial BI" />
        <img src="https://img.shields.io/badge/Power%20BI%20%2B%20Tableau-161B22?style=flat-square&logoColor=FFFFFF" alt="Power BI and Tableau" />
        <img src="https://img.shields.io/badge/Live%20Viz-Tableau%20Public-000000?style=flat-square&logo=tableau&logoColor=E2211C" alt="Tableau Live" />
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="top">
        <strong>Business Problem:</strong> Bridge raw consumer installment logs and default probability scoring into survival-adjusted unit economics, collections roll-rate cliffs, and breakeven APR underwriting policy.<br /><br />
        <strong>Architecture &amp; Stack:</strong> <code>DuckDB</code> + 4-stage <code>SQL</code> warehouse (25M+ raw rows -> <strong>9.59M</strong> borrower-MOB snapshots across <strong>896,019</strong> closed-end loans), <code>scikit-learn</code> monotonic WoE/IV scorecard (<code>IV &gt;= 0.02</code>, <code>VIF &lt;= 5.0</code>), <code>Streamlit</code> + <code>Plotly</code> pricing policy simulator.<br /><br />
        <strong>Key Findings &amp; Metrics</strong> <em>(Home Credit, 278,220 apps / 55,644 holdout)</em>:
        <ul>
          <li>Holdout calibration: <strong>Brier 0.0707</strong>, slope <strong>1.0314</strong>; realized default scales monotonically from <strong>1.64%</strong> (D1) to <strong>26.16%</strong> (D10).</li>
          <li>Expected loss jumps <strong>&gt;11x</strong> across deciles, lifting breakeven APR from <strong>11.7%</strong> (D1) to <strong>25.7%</strong> (D10) under bounded 50% EAD / 85% LGD.</li>
          <li>Attrition-aware Markov matrices pinpoint a sharp <strong>30-day collections cliff</strong> once accounts roll into <code>DPD 31-60</code>.</li>
        </ul>
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine"><img src="https://img.shields.io/badge/View%20Repository-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Repo" /></a>
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine/tree/master/sql"><img src="https://img.shields.io/badge/SQL%20Warehouse%20Marts-161B22?style=flat-square&logo=duckdb&logoColor=FFFFFF" alt="SQL Marts" /></a>
      </td>
      <td valign="top">
        <strong>Business Problem:</strong> Diagnose e-commerce seller revenue concentration, recurrence durability, and payment-method settlement lag to size embedded fintech lending (receivables anticipation &amp; working capital lines).<br /><br />
        <strong>Architecture &amp; Stack:</strong> <code>Python</code> (<code>Pandas</code>), <code>DuckDB</code> + analytical <code>SQL</code> (window functions, cohort &amp; Pareto queries producing 6 processed marts), 3-page <code>Power BI</code> star-schema report (<code>.pbix</code> + <code>.pdf</code>), and a <strong>live Tableau Public executive dashboard</strong>.<br /><br />
        <strong>Key Findings &amp; Metrics</strong> <em>(Olist Brazilian E-Commerce Dataset)</em>:
        <ul>
          <li><strong>Pareto Concentration:</strong> Top <strong>17.95%</strong> of sellers (533) drive <strong>80%</strong> of GMV (top 20% = <strong>82.29%</strong>); strong skewness (mean GMV <strong>R$4,451</strong> vs. median <strong>R$846</strong>).</li>
          <li><strong>Recurrence Profile:</strong> Sellers average <strong>5.41 active months</strong>, framing scoring filters to separate seasonal spikes from creditworthy merchants.</li>
          <li><strong>Payment Mix:</strong> <strong>78.46% Credit Card</strong> vs. <strong>17.96% Boleto</strong> quantifies addressable demand for automated receivables anticipation.</li>
        </ul>
        <a href="https://github.com/TotoPalacios/seller-financial-insights"><img src="https://img.shields.io/badge/View%20Repository-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Repo" /></a>
        <a href="https://public.tableau.com/app/profile/octavio.palacios/viz/SellerFinancialInsights/ExecutiveOverview"><img src="https://img.shields.io/badge/Live%20Tableau%20Dashboard-0D1117?style=flat-square&logo=tableau&logoColor=E2211C" alt="Live Tableau" /></a>
      </td>
    </tr>
  </tbody>
</table>

<br />

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="100%">
        <a href="https://github.com/TotoPalacios/chess-fraud-detection">05 · Chess Fair-Play Anomaly Detection &amp; Calibrated ML Pipeline</a>
        &nbsp;
        <img src="https://img.shields.io/badge/ANOMALY%20ML-161B22?style=flat-square&logoColor=FFFFFF" alt="Anomaly ML" />
        <img src="https://img.shields.io/badge/Parallel%20Stockfish-0D1117?style=flat-square&logoColor=FFFFFF" alt="Stockfish" />
        <img src="https://img.shields.io/badge/pytest-42%20passing-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="42 pytest" />
        <img src="https://img.shields.io/badge/OOF%20ROC--AUC-0.8827-E2211C?style=flat-square&logoColor=FFFFFF" alt="0.8827 AUC" />
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <strong>Business Problem:</strong> Identify subtle behavioral and move-quality anomalies in Lichess Blitz and Rapid games without leaking player identities or flagging legitimate high-rated players during forced or time-scramble sequences.<br /><br />
        <strong>Architecture &amp; Stack:</strong> <code>Python 3.13</code> · <code>ProcessPoolExecutor</code> parallel <code>Stockfish</code> (<code>MultiPV=2</code>, 40k nodes, incremental PGN caching) · <code>DuckDB</code> + <code>PyArrow/Parquet</code> · <code>scikit-learn</code> (<code>StratifiedGroupKFold</code> Platt-calibrated <code>HistGradientBoosting</code> &amp; <code>LogisticRegression</code>) · offline <code>Plotly</code> HTML dashboard (SHA-256 PII masking) · cross-platform <code>Tkinter</code> desktop inspector.<br /><br />
        <strong>Key Findings &amp; Verified Metrics</strong> <em>(3,000 out-of-sample baseline games across 6 Elo brackets; 253 scored profiles / 168 labeled)</em>:
        <ul>
          <li><strong>Calibrated ML Lift:</strong> Upgrades leak-free out-of-fold discrimination from <strong>0.6436</strong> heuristic ROC-AUC to <strong>0.8827 OOF ROC-AUC</strong> (<strong>0.7957 OOF PR-AUC</strong>, <strong>0.1363 Brier</strong>), holding <strong>0.0% <code>HIGH_RISK</code> control FPR</strong> (0/118).</li>
          <li><strong>Robust Telemetry &amp; Self-Baselines:</strong> Filters opening theory (<code>ply &lt;= 16</code>), decided positions, forced moves, and clock scrambles (<code>&lt; 30s</code>), pairing order-statistic-adjusted cross-sectional Z-scores with Median/MAD personal historical baselines.</li>
        </ul>
        <a href="https://github.com/TotoPalacios/chess-fraud-detection"><img src="https://img.shields.io/badge/View%20Repository-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="View Repository" /></a>
        <a href="https://github.com/TotoPalacios/chess-fraud-detection/blob/main/METHODOLOGY.md"><img src="https://img.shields.io/badge/Mathematical%20Methodology-161B22?style=flat-square&logoColor=FFFFFF" alt="Methodology" /></a>
      </td>
    </tr>
  </tbody>
</table>

<br />

<img src="./assets/carp-divider.svg" width="100%" alt="" />

## 03 · Background & Tech Stack Matrix

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="50%">Experience, Education &amp; Certifications</th>
      <th align="left" width="50%">Verified Tech Stack (From Audited Repositories)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="top">
        <strong>PwC Argentina — Tax Analyst / Acting Senior</strong><br />
        <sub><em>US Asset &amp; Wealth Management Tax · Jan 2023 - Oct 2024</em></sub>
        <ul>
          <li>Led preparation and review of US federal and state tax filings for Asset &amp; Wealth Management funds under strict regulatory deadlines.</li>
          <li>Reconciled complex multi-entity trial balances under <strong>US GAAP</strong> and automated recurring reporting and ETL workflows using <strong>Alteryx Designer</strong> and <strong>Excel</strong>.</li>
        </ul>
        <strong>University of Buenos Aires (UBA)</strong><br />
        <sub><em>Bachelor's in Business Administration (In Progress) · Buenos Aires, AR</em></sub>
        <br /><br />
        <strong>Certifications</strong><br />
        <img src="https://img.shields.io/badge/Alteryx-Designer%20Core-E2211C?style=flat-square&logo=alteryx&logoColor=FFFFFF&labelColor=0D1117" alt="Alteryx Core" />
        <img src="https://img.shields.io/badge/AWS-Certified-FFFFFF?style=flat-square&logo=amazonaws&logoColor=E2211C&labelColor=161B22" alt="AWS" />
        <img src="https://img.shields.io/badge/SAP-Certified-FFFFFF?style=flat-square&logo=sap&logoColor=E2211C&labelColor=161B22" alt="SAP" />
        <img src="https://img.shields.io/badge/Google%20Cloud-Certified-FFFFFF?style=flat-square&logo=googlecloud&logoColor=E2211C&labelColor=161B22" alt="Google Cloud" />
        <img src="https://img.shields.io/badge/SQL-Data%20Science-8B949E?style=flat-square&logo=postgresql&logoColor=FFFFFF&labelColor=000000" alt="SQL" />
      </td>
      <td valign="top">
        <strong>Data Warehousing &amp; Analytical SQL</strong><br />
        <img src="https://img.shields.io/badge/DuckDB-0D1117?style=flat-square&logo=duckdb&logoColor=E2211C" alt="DuckDB" />
        <img src="https://img.shields.io/badge/SQL%20Marts-161B22?style=flat-square&logo=databricks&logoColor=FFFFFF" alt="SQL" />
        <img src="https://img.shields.io/badge/PyArrow%20%2F%20Parquet-000000?style=flat-square&logoColor=FFFFFF" alt="PyArrow Parquet" />
        <img src="https://img.shields.io/badge/Alteryx%20ETL-161B22?style=flat-square&logo=alteryx&logoColor=E2211C" alt="Alteryx" />
        <br /><br />
        <strong>Quant, Econometrics &amp; Machine Learning</strong><br />
        <img src="https://img.shields.io/badge/Python%203.13-E2211C?style=flat-square&logo=python&logoColor=FFFFFF" alt="Python" />
        <img src="https://img.shields.io/badge/NumPy-0D1117?style=flat-square&logo=numpy&logoColor=FFFFFF" alt="NumPy" />
        <img src="https://img.shields.io/badge/Pandas-161B22?style=flat-square&logo=pandas&logoColor=FFFFFF" alt="Pandas" />
        <img src="https://img.shields.io/badge/SciPy-0D1117?style=flat-square&logo=scipy&logoColor=E2211C" alt="SciPy" />
        <img src="https://img.shields.io/badge/statsmodels-161B22?style=flat-square&logoColor=FFFFFF" alt="statsmodels" />
        <img src="https://img.shields.io/badge/scikit--learn-000000?style=flat-square&logo=scikitlearn&logoColor=E2211C" alt="scikit-learn" />
        <br /><br />
        <strong>Business Intelligence &amp; Executive Simulators</strong><br />
        <img src="https://img.shields.io/badge/Power%20BI-161B22?style=flat-square&logo=powerbi&logoColor=E2211C" alt="Power BI" />
        <img src="https://img.shields.io/badge/Tableau%20Public-0D1117?style=flat-square&logo=tableau&logoColor=FFFFFF" alt="Tableau" />
        <img src="https://img.shields.io/badge/Streamlit-E2211C?style=flat-square&logo=streamlit&logoColor=FFFFFF" alt="Streamlit" />
        <img src="https://img.shields.io/badge/Plotly-161B22?style=flat-square&logo=plotly&logoColor=FFFFFF" alt="Plotly" />
        <img src="https://img.shields.io/badge/Excel-000000?style=flat-square&logo=microsoftexcel&logoColor=8B949E" alt="Excel" />
        <br /><br />
        <strong>Engineering, Testing &amp; Reproducibility</strong><br />
        <img src="https://img.shields.io/badge/pytest%20(94%20tests)-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="pytest" />
        <img src="https://img.shields.io/badge/Ruff-161B22?style=flat-square&logo=ruff&logoColor=FFFFFF" alt="Ruff" />
        <img src="https://img.shields.io/badge/Git%20%2F%20GitHub-000000?style=flat-square&logo=github&logoColor=FFFFFF" alt="Git" />
        <img src="https://img.shields.io/badge/Jupyter-161B22?style=flat-square&logo=jupyter&logoColor=8B949E" alt="Jupyter" />
      </td>
    </tr>
  </tbody>
</table>

<br />

<img src="./assets/carp-divider.svg" width="100%" alt="" />

<div align="center">

Open to roles in **Data Analytics**, **Business Intelligence**, **Credit Risk**, and **Commercial Finance / FP&A**.

<br />

[![Connect on LinkedIn](https://img.shields.io/badge/Connect%20on%20LinkedIn-Octavio%20Palacios-E2211C?style=for-the-badge&logo=linkedin&logoColor=FFFFFF&labelColor=0D1117)](https://www.linkedin.com/in/palaciosoctavio/)
[![Tableau Portfolio](https://img.shields.io/badge/Explore%20Dashboards-Tableau%20Public-161B22?style=for-the-badge&logo=tableau&logoColor=E2211C&labelColor=000000)](https://public.tableau.com/app/profile/octavio.palacios)
[![Email Me](https://img.shields.io/badge/Send%20Email-palaciosoctavio%40outlook.com-0D1117?style=for-the-badge&logo=microsoftoutlook&logoColor=FFFFFF&labelColor=161B22)](mailto:palaciosoctavio@outlook.com)

</div>
