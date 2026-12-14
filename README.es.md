[![en](https://img.shields.io/badge/lang-en-blue.svg)](README.md)
[![es](https://img.shields.io/badge/lang-es-yellow.svg)](README.es.md)

<img src="./assets/custom-banner.svg" width="100%" alt="Octavio Palacios - Banner Visual CARP" />

<h1 align="center">Octavio Palacios</h1>

**Motores de Riesgo Cuantitativo · Modelos de FP&A Corporativo · Warehouses Analíticos · BI Ejecutivo**

<p align="justify">
Construyo motores reproducibles y testeados de modelado financiero, warehouses analíticos en SQL/DuckDB y simuladores interactivos de decisión en <strong>Python</strong> - abarcando stress testing macroeconómico dual CECL/IFRS 9, bridges de varianza multimoneda PVM+FX, scorecards de riesgo crediticio y pipelines de ML calibrado.
</p>

[![Tableau Public](https://img.shields.io/badge/Tableau%20Public-Dashboards%20en%20Vivo-0D1117?style=for-the-badge&logo=tableau&logoColor=FFFFFF&labelColor=E2211C)](https://public.tableau.com/app/profile/octavio.palacios)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Octavio%20Palacios-0D1117?style=for-the-badge&logo=linkedin&logoColor=E2211C&labelColor=161B22)](https://www.linkedin.com/in/palaciosoctavio/)
[![Ubicación](https://img.shields.io/badge/Buenos%20Aires%2C%20AR-0D1117?style=for-the-badge&logo=googlemaps&logoColor=E2211C&labelColor=000000)](https://github.com/TotoPalacios)

<br />

<img src="./assets/carp-divider.svg" width="100%" alt="" />

## 01 · Mapa de Proyectos

<img src="./assets/map-carp.es.svg" width="100%" alt="Mapa de Proyectos de Octavio Palacios - Ecosistema Analítico Conectado" />

<sub>
<img src="./assets/swatch-red.svg" width="11" height="11" alt="Muestra roja" /> <strong>Rojo</strong> (<code>#E2211C</code>): Credit Risk &amp; FP&amp;A<br />
<img src="./assets/swatch-white.svg" width="11" height="11" alt="Muestra blanca" /> <strong>Blanco</strong> (<code>#FFFFFF</code>): BI Comercial<br />
<img src="./assets/swatch-silver.svg" width="11" height="11" alt="Muestra plateada" /> <strong>Plateado</strong> (<code>#8B949E</code>): ML de Anomalías<br /><br />
Stack unificado: pipeline en DuckDB, Python y BI
</sub>

<br />

<img src="./assets/carp-divider.svg" width="100%" alt="" />

## 02 · Proyectos en Detalle

### Motores Core de Finanzas Cuantitativas y Riesgo

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="100%">
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine">01 · Motor de Stress Testing Macroeconómico CECL e IFRS 9</a>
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
        <strong>Problema:</strong> Cuantificar reservas de pérdida crediticia bajo doble estándar contable (US GAAP CECL ASC 326 vs. efecto cliff SICR de IFRS 9), conciliar roll-forwards trimestrales de ACL (Allowance for Credit Losses) y estresar el P&amp;L bancario y los ratios de capital CET1 de Basilea III ante escenarios macroeconómicos adversos.<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>Python 3.12+</code> · <code>DuckDB</code> · <code>PyArrow/Parquet</code> · <code>statsmodels</code> (9 modelos satélite macro logit-OLS por segmento y target) · <code>SciPy</code> · <code>scikit-learn</code> · transiciones estocásticas de Markov 3x3 para stages IFRS 9 · suite de validación OOT inspirada en SR 26-2 y sensibilidad OAT Tornado · simulador en <code>Streamlit</code> + <code>Plotly</code> de 4 pestañas · <code>Ruff</code>.<br /><br />
        <strong>Resultados Verificados</strong> <em>(cartera de 5,000 préstamos por $255.02M en Consumer Unsecured, Auto y SME Commercial)</em>:
        <ul>
          <li><strong>Brecha de Provisionamiento Dual:</strong> ECL ponderado a 12Q bajo CECL de <strong>$13.75M (5.39%)</strong> vs. IFRS 9 de <strong>$12.54M (4.92%)</strong>, aislando un salto cliff SICR de <strong>+$2.89M</strong> en IFRS 9 bajo ponderaciones 50/35/15 (Base/Adverso/Severo).</li>
          <li><strong>Roll-Forward de ACL y Sensibilidad de Capital:</strong> Concilia <code>ACL Inicial + Provisión - Castigos + Recuperos = ACL Final</code>; el escenario Severo comprime el CET1 mínimo a <strong>6.07%</strong> (CECL) / <strong>5.32%</strong> (IFRS 9) frente al umbral de 7.0% mínimo + CCB de Basilea III.</li>
          <li><strong>Validación y Drivers Tornado:</strong> <strong>9/9 PASS</strong> en todos los gates de diagnóstico de modelos satélite (MAPE OOT cronológico a 16Q de <code>0.92%-9.52%</code>, todos los VIF macro <code>&lt; 5.0</code>); el Pico de Desempleo (+/-150 bps) genera una variación de <strong>$9.20M</strong> en CECL ponderado y <strong>584.5 bps</strong> en el CET1 mínimo Severo.</li>
        </ul>
        <a href="https://cecl-macro-stress-engine.streamlit.app/"><img src="./assets/cecl-simulator-preview.es.png" alt="Simulador de Stress Testing CECL e IFRS 9" width="100%" /></a>
        <br /><br />
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine"><img src="https://img.shields.io/badge/Ver%20Repositorio-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Ver Repositorio" /></a>
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine/blob/main/src/cecl_macro_stress_engine/validation.py"><img src="https://img.shields.io/badge/Suite%20Validaci%C3%B3n%20MRM-161B22?style=flat-square&logo=python&logoColor=FFFFFF" alt="Suite de Validación" /></a>
        <a href="https://cecl-macro-stress-engine.streamlit.app/"><img src="https://img.shields.io/badge/Simulador%20Streamlit-Abrir%20App-0D1117?style=flat-square&logo=streamlit&logoColor=E2211C&labelColor=161B22" alt="Simulador Streamlit en Vivo" /></a>
      </td>
    </tr>
  </tbody>
</table>

<br />

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="100%">
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow-engine">02 · Motor FP&amp;A de Bridge PVM+FX y Flujo de Fondos Estocástico - 🚧 WIP 🚧</a>
        <br /><br />
        <img src="https://img.shields.io/badge/FP%26A%20CORPORATIVO-E2211C?style=flat-square&logoColor=FFFFFF" alt="FP&amp;A Corporativo" />
        <img src="https://img.shields.io/badge/Tesorer%C3%ADa%20%26%20Monte%20Carlo-161B22?style=flat-square&logoColor=FFFFFF" alt="Monte Carlo" />
        <img src="https://img.shields.io/badge/pytest-18%20passing-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="18 pytest" />
        <img src="https://img.shields.io/badge/Tolerancia%20Recon-%3C1e--6-000000?style=flat-square&logoColor=FFFFFF" alt="Conciliación" />
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <strong>Problema:</strong> Descomponer la varianza multimoneda Budget vs. Actual de ingresos y margen bruto en efectos operativos exactos vs. tipo de cambio (FX), conectando capital de trabajo en 3 estados US GAAP (DSO/DPO) con proyecciones basadas en drivers y riesgo probabilístico de liquidez.<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>Python 3.13</code> · <code>DuckDB</code> + <code>PyArrow/Parquet</code> (<code>FPAWarehouse</code> con 5 vistas/marts en SQL) · <code>NumPy</code> · <code>Pandas</code> · <code>SciPy</code> (descomposición de Cholesky PSD para shocks correlacionados de 5 factores) · <code>Streamlit</code> · <code>Plotly</code> · <code>Ruff</code>.<br /><br />
        <strong>Resultados Verificados</strong> <em>(modelo multirregional de 24 meses: US/USD, Brazil/BRL, Mexico/MXN en Marketplace, Payments y Merchant Services)</em>:
        <ul>
          <li><strong>Conciliación Exacta PVM + FX:</strong> Conecta <strong>$422.12M</strong> de Budget con <strong>$421.37M</strong> de Actual (<code>-$0.58M</code> Volumen, <code>+$2.57M</code> Mix, <code>-$0.72M</code> Precio/Take-Rate, <code>-$2.03M</code> FX) sin residuo sin explicar (<code>error máx. 1.19e-7 &lt; 1e-6</code>).</li>
          <li><strong>Roll-Forward de Caja US GAAP en 3 Estados:</strong> Garantiza identidades contables mensuales y trimestrales en 24M Actuals (<strong>$121.10M</strong> EBITDA, <strong>$74.13M</strong> FCF, <strong>$224.13M</strong> caja final) y escenarios a 18M Base/Upside/Downside (<strong>$225.09M</strong> a <strong>$328.72M</strong> de caja final).</li>
          <li><strong>Monte Carlo Correlacionado (5,000 Trayectorias) y Tornado:</strong> La simulación vectorizada con Cholesky arroja bandas de caja final a 18M de <strong>P10 $262.21M / P50 $284.62M / P90 $310.30M</strong> (<code>0.0%</code> probabilidad de caja negativa); los principales drivers Tornado sobre FCF son Take Rate (spread de <strong>$22.89M</strong>), Shock FX (<strong>$19.07M</strong>) y Churn (<strong>$17.59M</strong>).</li>
        </ul>
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow-engine"><img src="https://img.shields.io/badge/Ver%20Repositorio-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Ver Repositorio" /></a>
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow-engine/blob/main/src/fpa_engine/variance.py"><img src="https://img.shields.io/badge/Bridge%20PVM%2BFX-161B22?style=flat-square&logo=python&logoColor=FFFFFF" alt="Bridge de Varianza" /></a>
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow-engine/blob/main/src/fpa_engine/monte_carlo.py"><img src="https://img.shields.io/badge/Monte%20Carlo%20Cholesky-0D1117?style=flat-square&logo=scipy&logoColor=E2211C" alt="Monte Carlo" /></a>
      </td>
    </tr>
  </tbody>
</table>

### Originación Crediticia, BI Comercial y ML de Anomalías

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="50%">
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine">03 · Credit Vintage Risk y Unit Economics</a>
        <br /><br />
        <img src="https://img.shields.io/badge/Credit%20Scoring-E2211C?style=flat-square&logoColor=FFFFFF" alt="Credit Scoring" />
        <img src="https://img.shields.io/badge/DuckDB%20%2B%20SQL-161B22?style=flat-square&logoColor=FFFFFF" alt="DuckDB" />
        <img src="https://img.shields.io/badge/pytest-6%20invariants-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="6 tests" />
      </th>
      <th align="left" width="50%">
        <a href="https://github.com/TotoPalacios/seller-financial-insights">04 · Seller Financial Insights (Olist)</a>
        <br /><br />
        <img src="https://img.shields.io/badge/BI%20Comercial-E2211C?style=flat-square&logoColor=FFFFFF" alt="BI Comercial" />
        <img src="https://img.shields.io/badge/Power%20BI%20%2B%20Tableau-161B22?style=flat-square&logoColor=FFFFFF" alt="Power BI y Tableau" />
        <img src="https://img.shields.io/badge/Viz%20en%20Vivo-Tableau%20Public-000000?style=flat-square&logo=tableau&logoColor=E2211C" alt="Tableau en Vivo" />
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="top">
        <strong>Problema:</strong> Conectar historiales crudos de cuotas de consumo y scoring de probabilidad de default con unit economics ajustados por supervivencia, saltos de roll-rate en cobranzas y políticas de pricing con APR de breakeven.<br /><br />
        <strong>Arquitectura y Stack:</strong> Warehouse en <code>DuckDB</code> + <code>SQL</code> en 4 etapas (25M+ filas crudas -> <strong>9.59M</strong> snapshots prestatario-MOB en <strong>896,019</strong> préstamos), scorecard monotónico WoE/IV en <code>scikit-learn</code> (<code>IV &gt;= 0.02</code>, <code>VIF &lt;= 5.0</code>) y simulador de pricing en <code>Streamlit</code> + <code>Plotly</code>.<br /><br />
        <strong>Resultados Verificados</strong> <em>(Home Credit, 278,220 solicitudes / 55,644 holdout)</em>:
        <ul>
          <li>Calibración en holdout: <strong>Brier 0.0707</strong>, pendiente <strong>1.0314</strong>; el default observado escala monotónicamente de <strong>1.64%</strong> (D1) a <strong>26.16%</strong> (D10).</li>
          <li>La pérdida esperada crece <strong>&gt;11x</strong> entre deciles, elevando la APR de breakeven de <strong>11.7%</strong> (D1) a <strong>25.7%</strong> (D10) bajo supuestos acotados de 50% EAD / 85% LGD.</li>
          <li>Las matrices de Markov ajustadas por attrition exponen un marcado <strong>cliff de cobranzas a los 30 días</strong> cuando las cuentas pasan a <code>DPD 31-60</code>.</li>
        </ul>
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine"><img src="https://img.shields.io/badge/Ver%20Repositorio-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Repo" /></a>
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine/tree/master/sql"><img src="https://img.shields.io/badge/SQL%20Warehouse%20Marts-161B22?style=flat-square&logo=duckdb&logoColor=FFFFFF" alt="SQL Marts" /></a>
      </td>
      <td valign="top">
        <strong>Problema:</strong> Diagnosticar concentración de ingresos de sellers en e-commerce, recurrencia de actividad y demoras de acreditación por medio de pago para dimensionar productos de embedded fintech (adelanto de cobros y líneas de capital de trabajo).<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>Python</code> (<code>Pandas</code>), <code>DuckDB</code> + queries analíticas en <code>SQL</code> (window functions, cohortes y Pareto generando 6 marts), reporte en <code>Power BI</code> de 3 páginas en esquema estrella (<code>.pbix</code> + <code>.pdf</code>) y <strong>dashboard en vivo en Tableau Public</strong>.<br /><br />
        <strong>Resultados Verificados</strong> <em>(Olist Brazilian E-Commerce Dataset)</em>:
        <ul>
          <li><strong>Concentración de Pareto:</strong> El top <strong>17.95%</strong> de sellers (533) genera el <strong>80%</strong> del GMV (top 20% = <strong>82.29%</strong>); fuerte asimetría (GMV promedio <strong>R$4,451</strong> vs. mediana <strong>R$846</strong>).</li>
          <li><strong>Perfil de Recurrencia:</strong> Los sellers promedian <strong>5.41 meses activos</strong>, definiendo filtros de scoring para separar picos estacionales de comercios consistentes.</li>
          <li><strong>Mix de Medios de Pago:</strong> <strong>78.46% Tarjeta de Crédito</strong> vs. <strong>17.96% Boleto</strong> cuantifica la demanda direccionable para adelanto automático de cobros.</li>
        </ul>
        <a href="https://github.com/TotoPalacios/seller-financial-insights"><img src="https://img.shields.io/badge/Ver%20Repositorio-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Repo" /></a>
        <a href="https://public.tableau.com/app/profile/octavio.palacios/viz/SellerFinancialInsights/ExecutiveOverview"><img src="https://img.shields.io/badge/Dashboard%20Tableau%20en%20Vivo-0D1117?style=flat-square&logo=tableau&logoColor=E2211C" alt="Tableau en Vivo" /></a>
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
        <img src="https://img.shields.io/badge/ML%20DE%20ANOMAL%C3%8DAS-161B22?style=flat-square&logoColor=FFFFFF" alt="ML de Anomalías" />
        <img src="https://img.shields.io/badge/Stockfish%20Paralelo-0D1117?style=flat-square&logoColor=FFFFFF" alt="Stockfish" />
        <img src="https://img.shields.io/badge/pytest-42%20passing-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="42 pytest" />
        <img src="https://img.shields.io/badge/OOF%20ROC--AUC-0.8827-E2211C?style=flat-square&logoColor=FFFFFF" alt="0.8827 AUC" />
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <strong>Problema:</strong> Detectar anomalías de comportamiento y precisión de jugadas en partidas Blitz y Rapid de Lichess sin filtración de identidades entre folds ni falsos positivos sobre jugadores fuertes en posiciones forzadas o apuros de tiempo.<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>Python 3.13</code> · <code>Stockfish</code> en paralelo vía <code>ProcessPoolExecutor</code> (<code>MultiPV=2</code>, 40k nodos, caché incremental de PGN) · <code>DuckDB</code> + <code>PyArrow/Parquet</code> · <code>scikit-learn</code> (<code>HistGradientBoosting</code> y <code>LogisticRegression</code> calibrados con Platt bajo <code>StratifiedGroupKFold</code>) · dashboard HTML offline en <code>Plotly</code> (ofuscación SHA-256) · inspector de escritorio multiplataforma en <code>Tkinter</code>.<br /><br />
        <strong>Resultados Verificados</strong> <em>(3,000 partidas baseline out-of-sample en 6 franjas de Elo; 253 perfiles scoreados / 168 etiquetados)</em>:
        <ul>
          <li><strong>Mejora con ML Calibrado:</strong> Eleva la discriminación out-of-fold libre de fuga desde <strong>0.6436</strong> de ROC-AUC heurístico hasta <strong>0.8827 OOF ROC-AUC</strong> (<strong>0.7957 OOF PR-AUC</strong>, <strong>0.1363 Brier</strong>), manteniendo <strong>0.0% de FPR en control para <code>HIGH_RISK</code></strong> (0/118).</li>
          <li><strong>Telemetría Robusta y Self-Baselines:</strong> Filtra teoría de apertura (<code>ply &lt;= 16</code>), posiciones definidas, jugadas forzadas y apuros de reloj (<code>&lt; 30s</code>), combinando Z-scores transversales ajustados por estadísticos de orden con baselines históricos personales (Mediana/MAD).</li>
        </ul>
        <a href="https://github.com/TotoPalacios/chess-fraud-detection"><img src="https://img.shields.io/badge/Ver%20Repositorio-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Ver Repositorio" /></a>
        <a href="https://github.com/TotoPalacios/chess-fraud-detection/blob/main/METHODOLOGY.md"><img src="https://img.shields.io/badge/Metodolog%C3%ADa%20Matem%C3%A1tica-161B22?style=flat-square&logoColor=FFFFFF" alt="Metodología" /></a>
      </td>
    </tr>
  </tbody>
</table>

<br />

<img src="./assets/carp-divider.svg" width="100%" alt="" />

## 03 · Stack Principal y Toolkit de Ingeniería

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
        <strong>Testing y Calidad</strong><br /><br />
        <img src="https://img.shields.io/badge/pytest%20(94%20tests)-0D1117?style=flat-square&logo=pytest&logoColor=E2211C" alt="pytest" />
        <img src="https://img.shields.io/badge/Ruff-161B22?style=flat-square&logo=ruff&logoColor=FFFFFF" alt="Ruff" />
        <img src="https://img.shields.io/badge/Git%20%2F%20GitHub-000000?style=flat-square&logo=github&logoColor=FFFFFF" alt="Git" />
        <img src="https://img.shields.io/badge/Jupyter-161B22?style=flat-square&logo=jupyter&logoColor=8B949E" alt="Jupyter" />
      </td>
    </tr>
  </tbody>
</table>

<br />

<div align="center">

[![Todos los Repositorios](https://img.shields.io/badge/Explor%C3%A1%20los%20Repos-TotoPalacios-E2211C?style=for-the-badge&logo=github&logoColor=FFFFFF&labelColor=0D1117)](https://github.com/TotoPalacios?tab=repositories)
[![Tableau Public](https://img.shields.io/badge/Tableau%20Public-Dashboards%20en%20Vivo-161B22?style=for-the-badge&logo=tableau&logoColor=E2211C&labelColor=000000)](https://public.tableau.com/app/profile/octavio.palacios)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Conectar-0D1117?style=for-the-badge&logo=linkedin&logoColor=FFFFFF&labelColor=161B22)](https://www.linkedin.com/in/palaciosoctavio/)

</div>
