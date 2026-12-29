<p align="center">
  <strong>English</strong> · <a href="https://github.com/TotoPalacios/TotoPalacios/blob/main/README.es.md">Español</a>
</p>

<img src="./assets/custom-banner.svg" width="100%" alt="Octavio Palacios - Visual Banner" />

<h1 align="center">Octavio Palacios</h1>

**Quantitative Risk Engines · Corporate FP&A Models · Analytical Warehouses · Executive BI**

<p align="justify">
I build reproducible, test-verified financial modeling engines, SQL/DuckDB analytical warehouses, and interactive decision simulators in <strong>Python</strong> - spanning dual-standard CECL/IFRS 9 macro stress testing, multi-currency PVM+FX variance bridges, consumer credit scorecards, and calibrated ML pipelines.
</p>

[![Tableau Public](https://img.shields.io/badge/Tableau%20Public-Live%20Dashboards-0D1117?style=for-the-badge&logo=tableau&logoColor=FFFFFF&labelColor=E2211C)](https://public.tableau.com/app/profile/octavio.palacios)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Octavio%20Palacios-0D1117?style=for-the-badge&logo=linkedin&logoColor=E2211C&labelColor=161B22)](https://www.linkedin.com/in/palaciosoctavio/)
[![Location](https://img.shields.io/badge/Buenos%20Aires%2C%20AR-0D1117?style=for-the-badge&logo=googlemaps&logoColor=E2211C&labelColor=000000)](https://github.com/TotoPalacios)

<br />

<img src="./assets/section-divider.svg" width="100%" alt="" />

## 01 · Project Map

<img src="./assets/project-map.svg" width="100%" alt="Octavio Palacios Project Map - Connected Analytical Ecosystem" />

<sub>
<img src="./assets/swatch-red.svg" width="11" height="11" alt="Red swatch" /> <strong>Red</strong> (<code>#E2211C</code>): Credit Risk &amp; FP&amp;A<br />
<img src="./assets/swatch-white.svg" width="11" height="11" alt="White swatch" /> <strong>White</strong> (<code>#FFFFFF</code>): Commercial BI<br />
<img src="./assets/swatch-silver.svg" width="11" height="11" alt="Silver swatch" /> <strong>Silver</strong> (<code>#8B949E</code>): Anomaly ML<br /><br />
Unified stack: DuckDB, Python &amp; BI pipeline
</sub>

<br />

<img src="./assets/section-divider.svg" width="100%" alt="" />

## 02 · Projects Up Close

### Core Quantitative Finance & Risk Engines

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="100%">
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine">01 · CECL &amp; IFRS 9 Macroeconomic Stress Testing Engine</a>
        <br /><br />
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
        <strong>Problem:</strong> Quantify dual-standard loan loss reserves (US GAAP CECL ASC 326 vs. IFRS 9 SICR cliff effect), reconcile quarterly Allowance for Credit Losses (ACL) roll-forwards, and stress-test bank P&amp;L and Basel III CET1 capital ratios across macro scenarios.<br /><br />
        <strong>Architecture &amp; Stack:</strong> <code>Python 3.12+</code> · <code>DuckDB</code> · <code>PyArrow/Parquet</code> · <code>statsmodels</code> (9 segment-by-target logit-OLS macro satellites) · <code>SciPy</code> · <code>scikit-learn</code> · 3x3 stochastic IFRS 9 Markov stage transitions · SR 26-2-inspired OOT validation &amp; OAT Tornado suite · 4-tab <code>Streamlit</code> + <code>Plotly</code> simulator · <code>ruff</code>.<br /><br />
        <strong>Verified Outputs</strong> <em>(5,000-loan, $255.02M portfolio across Consumer Unsecured, Auto &amp; SME Commercial)</em>:
        <ul>
          <li><strong>Dual-Standard Provisioning Gap:</strong> 12Q probability-weighted CECL ECL of <strong>$13.75M (5.39%)</strong> vs. IFRS 9 <strong>$12.54M (4.92%)</strong>, isolating a <strong>+$2.89M</strong> IFRS 9 SICR cliff jump under 50/35/15 Base/Adverse/Severe weights.</li>
          <li><strong>ACL Roll-Forward &amp; Capital Sensitivity:</strong> Reconciles <code>Beginning ACL + Provision - Charge-Offs + Recoveries = Ending ACL</code>; Severe stress compresses trough CET1 to <strong>6.07%</strong> (CECL) / <strong>5.32%</strong> (IFRS 9) vs. the 7.0% Basel III minimum + CCB benchmark.</li>
          <li><strong>Validation &amp; Tornado Drivers:</strong> <strong>9/9 PASS</strong> across all satellite diagnostic gates (16Q chronological OOT MAPE <code>0.92%-9.52%</code>, all macro VIFs <code>&lt; 5.0</code>); Peak Unemployment (+/-150 bps) drives a <strong>$9.20M</strong> weighted CECL swing and <strong>584.5 bps</strong> Severe CET1 swing.</li>
        </ul>
        <a href="https://totopalacios.github.io/cecl-macro-stress-engine/"><img src="./assets/cecl-simulator-preview.png" alt="CECL &amp; IFRS 9 Macro Stress Engine Showcase" width="100%" /></a>
        <br /><br />
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine"><img src="https://img.shields.io/badge/View%20Repository-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="View Repository" /></a>
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine/blob/main/src/cecl_macro_stress_engine/validation.py"><img src="https://img.shields.io/badge/MRM%20Validation%20Suite-161B22?style=flat-square&logo=python&logoColor=FFFFFF" alt="Validation Suite" /></a>
        <a href="https://totopalacios.github.io/cecl-macro-stress-engine/"><img src="https://img.shields.io/badge/Live%20Showcase-Open%20Interactive%20Demo-0D1117?style=flat-square&logo=githubpages&logoColor=E2211C&labelColor=161B22" alt="Live Interactive Showcase" /></a>
      </td>
    </tr>
  </tbody>
</table>

<br />

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="100%">
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow">02 · FP&amp;A PVM+FX Variance Bridge &amp; Stochastic Cash Flow Engine</a>
        <br /><br />
        <img src="https://img.shields.io/badge/CORPORATE%20FP%26A-E2211C?style=flat-square&logoColor=FFFFFF" alt="Corporate FP&A" />
        <img src="https://img.shields.io/badge/Treasury%20%26%20Monte%20Carlo-161B22?style=flat-square&logoColor=FFFFFF" alt="Monte Carlo" />
        <img src="https://img.shields.io/badge/pytest-40%20passing-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="40 pytest" />
        <img src="https://img.shields.io/badge/Recon%20Tolerance-%3C1e--6-000000?style=flat-square&logoColor=FFFFFF" alt="Reconciliation" />
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <strong>Problem:</strong> Decompose multi-currency Budget vs. Actual revenue and gross profit into exact operational vs. FX effects while linking US GAAP 3-statement working capital (DSO/DPO) to driver-based forecasts and probabilistic liquidity risk.<br /><br />
        <strong>Architecture &amp; Stack:</strong> <code>Python 3.13</code> · <code>DuckDB</code> + <code>PyArrow/Parquet</code> (<code>FPAWarehouse</code> with 5 SQL views/marts) · <code>NumPy</code> · <code>Pandas</code> · <code>SciPy</code> (PSD Cholesky decomposition for 5-factor correlated shocks) · <code>FastAPI</code> (bounded LRU cache + GZip) · <code>React 19</code> + <code>Vite</code> + <code>Tailwind</code> + <code>Recharts</code> + <code>D3-Geo</code> (3D Americas globe &amp; 5-tab obsidian cockpit) · <code>Docker</code> / <code>Render</code> · <code>Streamlit</code> · <code>Plotly</code> · <code>ruff</code>.<br /><br />
        <strong>Verified Outputs</strong> <em>(24-month multi-region model: US/USD, Argentina/ARS, Brazil/BRL, Mexico/MXN across Marketplace, Payments &amp; Merchant Services)</em>:
        <ul>
          <li><strong>Exact PVM + FX Reconciliation:</strong> Bridges <strong>$474.46M</strong> Budget to <strong>$471.22M</strong> Actual (<code>-$0.03M</code> Volume, <code>+$1.81M</code> Mix, <code>+$0.48M</code> Price/Take-Rate, <code>-$5.51M</code> FX) with zero unexplained residual (<code>max error 9.31e-10 &lt; 1e-6</code>).</li>
          <li><strong>US GAAP 3-Statement Cash Roll-Forward:</strong> Enforces monthly &amp; quarterly accounting identities (<code>max error 2.98e-08 &lt; 1e-6</code>) across 24M Actuals (<strong>$134.18M</strong> EBITDA, <strong>$82.71M</strong> FCF, <strong>$232.71M</strong> ending cash) and 18M Base/Upside/Downside scenarios (<strong>$226.40M</strong> to <strong>$342.47M</strong> ending cash).</li>
          <li><strong>5,000-Path Correlated Monte Carlo &amp; Tornado:</strong> Vectorized Cholesky simulation yields 18M ending-cash bands of <strong>P10 $268.63M / P50 $293.75M / P90 $322.19M</strong> (<code>0.0%</code> negative-cash probability); top FCF Tornado levers are Take Rate (<strong>$24.92M</strong> spread), FX Rate Shock (<strong>$23.88M</strong>), and Monthly Churn (<strong>$19.20M</strong>).</li>
        </ul>
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow"><img src="https://raw.githubusercontent.com/TotoPalacios/fpa-variance-cashflow/main/docs/screenshots/executive_cockpit.png" alt="FP&amp;A Variance Bridge &amp; Cash Flow Cockpit" width="100%" /></a>
        <br /><br />
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow"><img src="https://img.shields.io/badge/View%20Repository-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="View Repository" /></a>
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow/blob/main/src/fpa_engine/variance.py"><img src="https://img.shields.io/badge/PVM%2BFX%20Bridge-161B22?style=flat-square&logo=python&logoColor=FFFFFF" alt="Variance Bridge" /></a>
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow/blob/main/src/fpa_engine/monte_carlo.py"><img src="https://img.shields.io/badge/Cholesky%20Monte%20Carlo-0D1117?style=flat-square&logo=scipy&logoColor=E2211C" alt="Monte Carlo" /></a>
      </td>
    </tr>
  </tbody>
</table>

### Credit Underwriting, Commercial BI & Anomaly ML

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="50%">
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine">03 · Credit Vintage Risk &amp; Unit Economics</a>
        <br /><br />
        <img src="https://img.shields.io/badge/Credit%20Scoring-E2211C?style=flat-square&logoColor=FFFFFF" alt="Credit Scoring" />
        <img src="https://img.shields.io/badge/DuckDB%20%2B%20FastAPI-161B22?style=flat-square&logoColor=FFFFFF" alt="DuckDB and FastAPI" />
        <img src="https://img.shields.io/badge/pytest-13%20tests-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="13 tests" />
      </th>
      <th align="left" width="50%">
        <a href="https://github.com/TotoPalacios/seller-financial-insights">04 · Seller Financial Insights (Olist)</a>
        <br /><br />
        <img src="https://img.shields.io/badge/Commercial%20BI-E2211C?style=flat-square&logoColor=FFFFFF" alt="Commercial BI" />
        <img src="https://img.shields.io/badge/Power%20BI%20%2B%20Tableau-161B22?style=flat-square&logoColor=FFFFFF" alt="Power BI and Tableau" />
        <img src="https://img.shields.io/badge/Live%20Viz-Tableau%20Public-000000?style=flat-square&logo=tableau&logoColor=E2211C" alt="Tableau Live" />
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="top">
        <strong>Problem:</strong> Connect raw consumer installment logs and default probability scoring to survival-adjusted unit economics, collections roll-rate cliffs, and breakeven APR underwriting policy.<br /><br />
        <strong>Architecture &amp; Stack:</strong> <code>DuckDB</code> + 4-stage <code>SQL</code> warehouse (25M+ raw rows -> <strong>9.59M</strong> borrower-MOB snapshots across <strong>896,019</strong> closed-end loans), monotonic WoE/IV scorecard (<code>IV &gt;= 0.02</code>, <code>VIF &lt;= 5.0</code>) + <code>HistGradientBoosting</code> challenger (2x2 Swap-Sets, PSI/CSI, bootstrapped CIs), IFRS 9 Markov P<sup>T</sup> &amp; macro stress tests, JSON artifact + containerized <code>FastAPI</code> <code>/v1/underwrite</code> (adverse-action reason codes &amp; limit haircuts), <code>Streamlit</code> + <code>Plotly</code> simulator, GitHub Actions CI.<br /><br />
        <strong>Verified Outputs</strong> <em>(Home Credit, 278,220 apps / 55,644 holdout)</em>:
        <ul>
          <li>Holdout calibration: <strong>Brier 0.0707</strong>, slope <strong>1.0314</strong>; realized default scales monotonically from <strong>1.64%</strong> (D1) to <strong>26.16%</strong> (D10).</li>
          <li>Expected loss jumps <strong>&gt;11x</strong> across deciles, lifting breakeven APR from <strong>11.7%</strong> (D1) to <strong>25.7%</strong> (D10) under bounded 50% EAD / 85% LGD.</li>
          <li>Attrition-aware Markov matrices expose a sharp <strong>30-day collections cliff</strong> once accounts roll into <code>DPD 31-60</code> and drive IFRS 9 Stage 1/2/3 ECL projections.</li>
        </ul>
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine"><img src="https://img.shields.io/badge/View%20Repository-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Repo" /></a>
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine/blob/master/docs/MODEL_CARD.md"><img src="https://img.shields.io/badge/SR%2011--7%20Model%20Card-161B22?style=flat-square&logoColor=FFFFFF" alt="Model Card" /></a>
        <a href="https://totopalacios.github.io/credit-vintage-risk-engine/"><img src="https://img.shields.io/badge/Live%20Showcase-0D1117?style=flat-square&logo=githubpages&logoColor=E2211C" alt="Live Showcase" /></a>
      </td>
      <td valign="top">
        <strong>Problem:</strong> Diagnose e-commerce seller revenue concentration, recurrence durability, and payment-method settlement lag to size embedded fintech lending (receivables anticipation &amp; working capital lines).<br /><br />
        <strong>Architecture &amp; Stack:</strong> <code>Python</code> (<code>Pandas</code>), <code>DuckDB</code> + analytical <code>SQL</code> (window functions, cohort &amp; Pareto queries generating 6 marts), 3-page <code>Power BI</code> star-schema report (<code>.pbix</code> + <code>.pdf</code>), and a <strong>live Tableau Public dashboard</strong>.<br /><br />
        <strong>Verified Outputs</strong> <em>(Olist Brazilian E-Commerce Dataset)</em>:
        <ul>
          <li><strong>Pareto Concentration:</strong> Top <strong>17.95%</strong> of sellers (533) drive <strong>80%</strong> of GMV (top 20% = <strong>82.29%</strong>); strong skewness (mean GMV <strong>R$4,451</strong> vs. median <strong>R$846</strong>).</li>
          <li><strong>Recurrence Profile:</strong> Sellers average <strong>5.41 active months</strong>, framing scoring filters to separate seasonal spikes from durable merchants.</li>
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
        <br /><br />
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
        <strong>Problem:</strong> Detect behavioral and move-quality anomalies in Lichess Blitz and Rapid games without leaking player identities or flagging legitimate high-rated players during forced or time-scramble sequences.<br /><br />
        <strong>Architecture &amp; Stack:</strong> <code>Python 3.13</code> · <code>ProcessPoolExecutor</code> parallel <code>Stockfish</code> (<code>MultiPV=2</code>, 40k nodes, incremental PGN caching) · <code>DuckDB</code> + <code>PyArrow/Parquet</code> · <code>scikit-learn</code> (<code>StratifiedGroupKFold</code> Platt-calibrated <code>HistGradientBoosting</code> &amp; <code>LogisticRegression</code>) · offline <code>Plotly</code> HTML dashboard (SHA-256 PII masking) · cross-platform <code>Tkinter</code> desktop inspector.<br /><br />
        <strong>Verified Outputs</strong> <em>(3,000 out-of-sample baseline games across 6 Elo brackets; 253 scored profiles / 168 labeled)</em>:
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

<img src="./assets/section-divider.svg" width="100%" alt="" />

## 03 · Core Stack & Engineering Toolkit

<table width="100%">
  <tbody>
    <tr>
      <td width="25%" valign="top">
        <strong>Data &amp; SQL Warehousing</strong><br /><br />
        <img src="https://img.shields.io/badge/DuckDB-0D1117?style=flat-square&logo=duckdb&logoColor=E2211C" alt="DuckDB" />
        <img src="https://img.shields.io/badge/SQL%20Marts-161B22?style=flat-square&logo=databricks&logoColor=FFFFFF" alt="SQL" />
        <img src="https://img.shields.io/badge/PyArrow%20%2F%20Parquet-000000?style=flat-square&logoColor=FFFFFF" alt="PyArrow Parquet" />
        <img src="https://img.shields.io/badge/Alteryx-161B22?style=flat-square&logo=alteryx&logoColor=E2211C" alt="Alteryx" />
      </td>
      <td width="25%" valign="top">
        <strong>Quant, Risk &amp; ML</strong><br /><br />
        <img src="https://img.shields.io/badge/Python%203.13-E2211C?style=flat-square&logo=python&logoColor=FFFFFF" alt="Python" />
        <img src="https://img.shields.io/badge/NumPy-0D1117?style=flat-square&logo=numpy&logoColor=FFFFFF" alt="NumPy" />
        <img src="https://img.shields.io/badge/Pandas-161B22?style=flat-square&logo=pandas&logoColor=FFFFFF" alt="Pandas" />
        <img src="https://img.shields.io/badge/SciPy-0D1117?style=flat-square&logo=scipy&logoColor=E2211C" alt="SciPy" />
        <img src="https://img.shields.io/badge/statsmodels-161B22?style=flat-square&logoColor=FFFFFF" alt="statsmodels" />
        <img src="https://img.shields.io/badge/scikit--learn-000000?style=flat-square&logo=scikitlearn&logoColor=E2211C" alt="scikit-learn" />
      </td>
      <td width="25%" valign="top">
        <strong>BI &amp; Simulators</strong><br /><br />
        <img src="https://img.shields.io/badge/Streamlit-E2211C?style=flat-square&logo=streamlit&logoColor=FFFFFF" alt="Streamlit" />
        <img src="https://img.shields.io/badge/Plotly-161B22?style=flat-square&logo=plotly&logoColor=FFFFFF" alt="Plotly" />
        <img src="https://img.shields.io/badge/Power%20BI-0D1117?style=flat-square&logo=powerbi&logoColor=E2211C" alt="Power BI" />
        <img src="https://img.shields.io/badge/Tableau%20Public-161B22?style=flat-square&logo=tableau&logoColor=FFFFFF" alt="Tableau" />
        <img src="https://img.shields.io/badge/Excel-000000?style=flat-square&logo=microsoftexcel&logoColor=8B949E" alt="Excel" />
      </td>
      <td width="25%" valign="top">
        <strong>Testing &amp; Production</strong><br /><br />
        <img src="https://img.shields.io/badge/pytest%20(123%20tests)-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="pytest" />
        <img src="https://img.shields.io/badge/FastAPI-161B22?style=flat-square&logo=fastapi&logoColor=FFFFFF" alt="FastAPI" />
        <img src="https://img.shields.io/badge/Docker-0D1117?style=flat-square&logo=docker&logoColor=E2211C" alt="Docker" />
        <img src="https://img.shields.io/badge/Ruff-161B22?style=flat-square&logo=ruff&logoColor=FFFFFF" alt="Ruff" />
        <img src="https://img.shields.io/badge/Git%20%2F%20GitHub-000000?style=flat-square&logo=github&logoColor=FFFFFF" alt="Git" />
        <img src="https://img.shields.io/badge/Jupyter-161B22?style=flat-square&logo=jupyter&logoColor=8B949E" alt="Jupyter" />
      </td>
    </tr>
  </tbody>
</table>

<br />

<div align="center">

[![All Repositories](https://img.shields.io/badge/Browse%20All%20Repos-TotoPalacios-E2211C?style=for-the-badge&logo=github&logoColor=FFFFFF&labelColor=0D1117)](https://github.com/TotoPalacios?tab=repositories)
[![Tableau Public](https://img.shields.io/badge/Tableau%20Public-Live%20Dashboards-161B22?style=for-the-badge&logo=tableau&logoColor=E2211C&labelColor=000000)](https://public.tableau.com/app/profile/octavio.palacios)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0D1117?style=for-the-badge&logo=linkedin&logoColor=FFFFFF&labelColor=161B22)](https://www.linkedin.com/in/palaciosoctavio/)

</div>
