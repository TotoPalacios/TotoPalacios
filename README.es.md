<p align="center">
  <a href="https://github.com/TotoPalacios/TotoPalacios/blob/main/README.md">English</a> · <strong>Español</strong>
</p>

<img src="./assets/custom-banner.svg" width="100%" alt="Octavio Palacios - Visual Banner" />

<h1 align="center">Octavio Palacios</h1>

**Motores de Riesgo Cuantitativo · Modelos de FP&A Corporativo · Warehouses Analíticos · BI Ejecutivo**

<p align="justify">
Desarrollo motores de modelado financiero reproducibles y validados con tests, warehouses analíticos en SQL/DuckDB y simuladores interactivos de decisión en <strong>Python</strong>, abarcando stress testing macroeconómico bajo doble normativa (CECL/IFRS 9), puentes de variación PVM+FX multimoneda, scorecards de crédito de consumo y pipelines de ML calibrados.
</p>

[![Tableau Public](https://img.shields.io/badge/Tableau%20Public-Live%20Dashboards-0D1117?style=for-the-badge&logo=tableau&logoColor=FFFFFF&labelColor=E2211C)](https://public.tableau.com/app/profile/octavio.palacios)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Octavio%20Palacios-0D1117?style=for-the-badge&logo=linkedin&logoColor=E2211C&labelColor=161B22)](https://www.linkedin.com/in/palaciosoctavio/)
[![Location](https://img.shields.io/badge/Buenos%20Aires%2C%20AR-0D1117?style=for-the-badge&logo=googlemaps&logoColor=E2211C&labelColor=000000)](https://github.com/TotoPalacios)

<br />

<img src="./assets/section-divider.svg" width="100%" alt="" />

## 01 · Mapa de Proyectos

<img src="./assets/project-map.svg" width="100%" alt="Octavio Palacios Project Map - Connected Analytical Ecosystem" />

<sub>
<img src="./assets/swatch-red.svg" width="11" height="11" alt="Red swatch" /> <strong>Rojo</strong> (<code>#E2211C</code>): Credit Risk &amp; FP&amp;A<br />
<img src="./assets/swatch-white.svg" width="11" height="11" alt="White swatch" /> <strong>Blanco</strong> (<code>#FFFFFF</code>): BI Comercial<br />
<img src="./assets/swatch-silver.svg" width="11" height="11" alt="Silver swatch" /> <strong>Plata</strong> (<code>#8B949E</code>): ML de Anomalías<br /><br />
Stack unificado: DuckDB, Python y pipeline de BI
</sub>

<br />

<img src="./assets/section-divider.svg" width="100%" alt="" />

## 02 · Proyectos en Detalle

### Motores de Finanzas Cuantitativas y Riesgo

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="100%">
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine">01 · Motor de Stress Testing Macroeconómico CECL &amp; IFRS 9</a>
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
        <strong>Problema:</strong> Cuantificar reservas para pérdidas crediticias bajo doble normativa (US GAAP CECL ASC 326 vs. el efecto escalón o <em>cliff effect</em> por SICR en IFRS 9), conciliar los roll-forwards trimestrales de la previsión por pérdidas crediticias (ACL) y someter a stress testing el P&amp;L bancario y los ratios de capital CET1 de Basilea III en distintos escenarios macroeconómicos.<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>Python 3.12+</code> · <code>DuckDB</code> · <code>PyArrow/Parquet</code> · <code>statsmodels</code> (9 modelos satélite macroeconómicos logit-OLS por segmento y variable objetivo) · <code>SciPy</code> · <code>scikit-learn</code> · transiciones estocásticas de estadios IFRS 9 mediante cadenas de Markov 3x3 · suite de validación OOT inspirada en SR 26-2 y análisis de sensibilidad Tornado OAT · simulador en <code>Streamlit</code> + <code>Plotly</code> de 4 pestañas · <code>ruff</code>.<br /><br />
        <strong>Resultados verificados</strong> <em>(cartera de 5,000 préstamos por $255.02M distribuida en Consumo sin Garantía, Prendario Automotor y PyME Comercial)</em>:
        <ul>
          <li><strong>Brecha de Previsionamiento Bajo Doble Normativa:</strong> ECL ponderada por probabilidad a 12 trimestres de <strong>$13.75M (5.39%)</strong> bajo CECL frente a <strong>$12.54M (4.92%)</strong> bajo IFRS 9, aislando un salto por <em>cliff effect</em> de SICR en IFRS 9 de <strong>+$2.89M</strong> con ponderaciones 50/35/15 (Base/Adverso/Severo).</li>
          <li><strong>Roll-Forward de ACL y Sensibilidad de Capital:</strong> Concilia <code>Beginning ACL + Provision - Charge-Offs + Recoveries = Ending ACL</code>; el escenario de estrés Severo comprime el piso de CET1 a <strong>6.07%</strong> (CECL) / <strong>5.32%</strong> (IFRS 9) frente al umbral de referencia de 7.0% (mínimo de Basilea III + CCB).</li>
          <li><strong>Validación y Drivers Tornado:</strong> <strong>9/9 PASS</strong> en todas las pruebas diagnósticas de los modelos satélite (MAPE OOT cronológico a 16 trimestres de <code>0.92%-9.52%</code>, todos los VIF macroeconómicos <code>&lt; 5.0</code>); el pico de desempleo (+/-150 bps) explica una variación de <strong>$9.20M</strong> en CECL ponderado y de <strong>584.5 bps</strong> en el CET1 del escenario Severo.</li>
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
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow">02 · Puente de Variación FP&amp;A PVM+FX y Motor Estocástico de Flujo de Caja</a>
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
        <strong>Problema:</strong> Descomponer los ingresos y la ganancia bruta multimoneda (Budget vs. Actual) en efectos operativos y cambiarios (FX) exactos, vinculando el capital de trabajo de los 3 estados contables bajo US GAAP (DSO/DPO) con proyecciones basadas en drivers y riesgo probabilístico de liquidez.<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>Python 3.13</code> · <code>DuckDB</code> + <code>PyArrow/Parquet</code> (<code>FPAWarehouse</code> con 5 vistas/marts SQL) · <code>NumPy</code> · <code>Pandas</code> · <code>SciPy</code> (descomposición de Cholesky PSD para shocks correlacionados de 5 factores) · <code>FastAPI</code> (caché LRU acotado + GZip) · <code>React 19</code> + <code>Vite</code> + <code>Tailwind</code> + <code>Recharts</code> + <code>D3-Geo</code> (globo 3D de América y cockpit obsidian de 5 pestañas) · <code>Docker</code> / <code>Render</code> · <code>Streamlit</code> · <code>Plotly</code> · <code>ruff</code>.<br /><br />
        <strong>Resultados verificados</strong> <em>(modelo multirregional de 24 meses: EE. UU./USD, Argentina/ARS, Brasil/BRL, México/MXN en Marketplace, Pagos y Servicios para Comercios)</em>:
        <ul>
          <li><strong>Conciliación Exacta PVM + FX:</strong> Conecta <strong>$474.46M</strong> de Budget con <strong>$471.22M</strong> de Actual (<code>-$0.03M</code> Volumen, <code>+$1.81M</code> Mix, <code>+$0.48M</code> Precio/Take-Rate, <code>-$5.51M</code> FX) sin residuo sin explicar (<code>max error 9.31e-10 &lt; 1e-6</code>).</li>
          <li><strong>Roll-Forward de Caja en 3 Estados Contables (US GAAP):</strong> Garantiza las identidades contables mensuales y trimestrales (<code>max error 2.98e-08 &lt; 1e-6</code>) a lo largo de 24 meses de datos reales (<strong>$134.18M</strong> de EBITDA, <strong>$82.71M</strong> de FCF, <strong>$232.71M</strong> de caja final) y escenarios Base/Upside/Downside a 18 meses (de <strong>$226.40M</strong> a <strong>$342.47M</strong> de caja final).</li>
          <li><strong>Simulación Monte Carlo Correlacionada (5,000 trayectorias) y Tornado:</strong> La simulación vectorizada con Cholesky arroja bandas de caja final a 18 meses de <strong>P10 $268.63M / P50 $293.75M / P90 $322.19M</strong> (<code>0.0%</code> de probabilidad de caja negativa); las principales palancas del Tornado sobre FCF son Take Rate (amplitud de <strong>$24.92M</strong>), Shock de FX (<strong>$23.88M</strong>) y Churn Mensual (<strong>$19.20M</strong>).</li>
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

### Underwriting Crediticio, BI Comercial y ML de Anomalías

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="50%">
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine">03 · Riesgo de Cosechas Crediticias (Vintage) y Unit Economics</a>
        <br /><br />
        <img src="https://img.shields.io/badge/Credit%20Scoring-E2211C?style=flat-square&logoColor=FFFFFF" alt="Credit Scoring" />
        <img src="https://img.shields.io/badge/DuckDB%20%2B%20FastAPI-161B22?style=flat-square&logoColor=FFFFFF" alt="DuckDB and FastAPI" />
        <img src="https://img.shields.io/badge/pytest-13%20tests-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="13 tests" />
      </th>
      <th align="left" width="50%">
        <a href="https://github.com/TotoPalacios/seller-financial-insights">04 · Análisis Financiero de Sellers (Olist)</a>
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
        <strong>Problema:</strong> Conectar registros crudos de cuotas de consumo y scoring de probabilidad de default con unit economics ajustados por supervivencia, saltos abruptos en roll-rates de cobranzas y políticas de underwriting basadas en APR de punto de equilibrio (breakeven).<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>DuckDB</code> + warehouse <code>SQL</code> en 4 etapas (más de 25M de filas crudas -> <strong>9.59M</strong> snapshots de cliente-MOB en <strong>896,019</strong> préstamos a plazo fijo), scorecard monotónico WoE/IV (<code>IV &gt;= 0.02</code>, <code>VIF &lt;= 5.0</code>) + challenger <code>HistGradientBoosting</code> (Swap-Sets 2x2, PSI/CSI, ICs por bootstrap), staging IFRS 9 por Markov P<sup>T</sup> y stress tests macro, artefacto JSON + API <code>FastAPI</code> <code>/v1/underwrite</code> en <code>Docker</code> (reason codes y haircuts de límite), simulador en <code>Streamlit</code> + <code>Plotly</code> y CI en GitHub Actions.<br /><br />
        <strong>Resultados verificados</strong> <em>(Home Credit, 278,220 solicitudes / 55,644 en holdout)</em>:
        <ul>
          <li>Calibración en holdout: <strong>Brier 0.0707</strong>, pendiente <strong>1.0314</strong>; el default observado escala de forma monotónica del <strong>1.64%</strong> (D1) al <strong>26.16%</strong> (D10).</li>
          <li>La pérdida esperada se multiplica por <strong>&gt;11x</strong> entre deciles, elevando la APR de breakeven del <strong>11.7%</strong> (D1) al <strong>25.7%</strong> (D10) bajo supuestos acotados de 50% de EAD / 85% de LGD.</li>
          <li>Las matrices de Markov ajustadas por desgaste (attrition) exponen un marcado <strong>punto de quiebre de cobranzas a los 30 días</strong> al pasar a <code>DPD 31-60</code> y proyectan ECL en estadios IFRS 9 (Stage 1/2/3).</li>
        </ul>
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine"><img src="https://img.shields.io/badge/View%20Repository-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Repo" /></a>
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine/blob/master/docs/MODEL_CARD.md"><img src="https://img.shields.io/badge/SR%2011--7%20Model%20Card-161B22?style=flat-square&logoColor=FFFFFF" alt="Model Card" /></a>
        <a href="https://totopalacios.github.io/credit-vintage-risk-engine/"><img src="https://img.shields.io/badge/Live%20Showcase-0D1117?style=flat-square&logo=githubpages&logoColor=E2211C" alt="Live Showcase" /></a>
      </td>
      <td valign="top">
        <strong>Problema:</strong> Diagnosticar la concentración de ingresos de sellers de e-commerce, la persistencia de su recurrencia y el desfase de liquidación según medio de pago para dimensionar productos de embedded fintech lending (adelanto de cuentas por cobrar y líneas de capital de trabajo).<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>Python</code> (<code>Pandas</code>), <code>DuckDB</code> + <code>SQL</code> analítico (window functions y consultas de cohortes y Pareto que generan 6 marts), reporte de 3 páginas en <code>Power BI</code> con esquema en estrella (<code>.pbix</code> + <code>.pdf</code>) y un <strong>dashboard interactivo en Tableau Public</strong>.<br /><br />
        <strong>Resultados verificados</strong> <em>(Dataset de E-Commerce Brasileño de Olist)</em>:
        <ul>
          <li><strong>Concentración de Pareto:</strong> El <strong>17.95%</strong> superior de los sellers (533) explica el <strong>80%</strong> del GMV (top 20% = <strong>82.29%</strong>), con marcada asimetría (GMV promedio de <strong>R$4,451</strong> frente a una mediana de <strong>R$846</strong>).</li>
          <li><strong>Perfil de Recurrencia:</strong> Los sellers promedian <strong>5.41 meses activos</strong>, lo que permite definir filtros de scoring para diferenciar picos estacionales de comercios con actividad sostenida.</li>
          <li><strong>Mix de Medios de Pago:</strong> <strong>78.46% Tarjeta de Crédito</strong> frente a <strong>17.96% Boleto</strong>, cuantificando la demanda direccionable para el adelanto automatizado de cuentas por cobrar.</li>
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
        <a href="https://github.com/TotoPalacios/chess-fraud-detection">05 · Detección de Anomalías de Fair-Play en Ajedrez y Pipeline de ML Calibrado</a>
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
        <strong>Problema:</strong> Detectar anomalías conductuales y de calidad de jugadas en partidas Blitz y Rápidas de Lichess sin filtrar identidades de jugadores (data leakage) ni marcar falsamente a jugadores legítimos de alto Elo durante secuencias forzadas o apuros de tiempo.<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>Python 3.13</code> · <code>Stockfish</code> en paralelo con <code>ProcessPoolExecutor</code> (<code>MultiPV=2</code>, 40k nodos, caché incremental de PGN) · <code>DuckDB</code> + <code>PyArrow/Parquet</code> · <code>scikit-learn</code> (<code>HistGradientBoosting</code> y <code>LogisticRegression</code> calibrados con Platt mediante <code>StratifiedGroupKFold</code>) · dashboard HTML offline en <code>Plotly</code> (enmascaramiento de PII con SHA-256) · inspector de escritorio multiplataforma en <code>Tkinter</code>.<br /><br />
        <strong>Resultados verificados</strong> <em>(3,000 partidas baseline out-of-sample en 6 franjas de Elo; 253 perfiles puntuados / 168 etiquetados)</em>:
        <ul>
          <li><strong>Ganancia del Modelo de ML Calibrado:</strong> Eleva la discriminación out-of-fold sin leakage de un ROC-AUC heurístico de <strong>0.6436</strong> a <strong>0.8827 OOF ROC-AUC</strong> (<strong>0.7957 OOF PR-AUC</strong>, <strong>0.1363 Brier</strong>), manteniendo una tasa de falsos positivos (FPR) de control en <code>HIGH_RISK</code> de <strong>0.0%</strong> (0/118).</li>
          <li><strong>Telemetría Robusta y Baselines Personales:</strong> Filtra teoría de aperturas (<code>ply &lt;= 16</code>), posiciones ya decididas, jugadas forzadas y apuros de reloj (<code>&lt; 30s</code>), combinando Z-scores transversales ajustados por estadísticos de orden con baselines históricos personales basados en Mediana/MAD.</li>
        </ul>
        <a href="https://github.com/TotoPalacios/chess-fraud-detection"><img src="https://img.shields.io/badge/View%20Repository-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="View Repository" /></a>
        <a href="https://github.com/TotoPalacios/chess-fraud-detection/blob/main/METHODOLOGY.md"><img src="https://img.shields.io/badge/Mathematical%20Methodology-161B22?style=flat-square&logoColor=FFFFFF" alt="Methodology" /></a>
      </td>
    </tr>
  </tbody>
</table>

<br />

<img src="./assets/section-divider.svg" width="100%" alt="" />

## 03 · Stack Principal y Herramientas de Ingeniería

<table width="100%">
  <tbody>
    <tr>
      <td width="25%" valign="top">
        <strong>Datos y SQL Warehousing</strong><br /><br />
        <img src="https://img.shields.io/badge/DuckDB-0D1117?style=flat-square&logo=duckdb&logoColor=E2211C" alt="DuckDB" />
        <img src="https://img.shields.io/badge/SQL%20Marts-161B22?style=flat-square&logo=databricks&logoColor=FFFFFF" alt="SQL" />
        <img src="https://img.shields.io/badge/PyArrow%20%2F%20Parquet-000000?style=flat-square&logoColor=FFFFFF" alt="PyArrow Parquet" />
        <img src="https://img.shields.io/badge/Alteryx-161B22?style=flat-square&logo=alteryx&logoColor=E2211C" alt="Alteryx" />
      </td>
      <td width="25%" valign="top">
        <strong>Quant, Riesgo y ML</strong><br /><br />
        <img src="https://img.shields.io/badge/Python%203.13-E2211C?style=flat-square&logo=python&logoColor=FFFFFF" alt="Python" />
        <img src="https://img.shields.io/badge/NumPy-0D1117?style=flat-square&logo=numpy&logoColor=FFFFFF" alt="NumPy" />
        <img src="https://img.shields.io/badge/Pandas-161B22?style=flat-square&logo=pandas&logoColor=FFFFFF" alt="Pandas" />
        <img src="https://img.shields.io/badge/SciPy-0D1117?style=flat-square&logo=scipy&logoColor=E2211C" alt="SciPy" />
        <img src="https://img.shields.io/badge/statsmodels-161B22?style=flat-square&logoColor=FFFFFF" alt="statsmodels" />
        <img src="https://img.shields.io/badge/scikit--learn-000000?style=flat-square&logo=scikitlearn&logoColor=E2211C" alt="scikit-learn" />
      </td>
      <td width="25%" valign="top">
        <strong>BI y Simuladores</strong><br /><br />
        <img src="https://img.shields.io/badge/Streamlit-E2211C?style=flat-square&logo=streamlit&logoColor=FFFFFF" alt="Streamlit" />
        <img src="https://img.shields.io/badge/Plotly-161B22?style=flat-square&logo=plotly&logoColor=FFFFFF" alt="Plotly" />
        <img src="https://img.shields.io/badge/Power%20BI-0D1117?style=flat-square&logo=powerbi&logoColor=E2211C" alt="Power BI" />
        <img src="https://img.shields.io/badge/Tableau%20Public-161B22?style=flat-square&logo=tableau&logoColor=FFFFFF" alt="Tableau" />
        <img src="https://img.shields.io/badge/Excel-000000?style=flat-square&logo=microsoftexcel&logoColor=8B949E" alt="Excel" />
      </td>
      <td width="25%" valign="top">
        <strong>Testing y Producción</strong><br /><br />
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
