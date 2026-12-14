[![en](https://img.shields.io/badge/lang-en-blue.svg)](README.md)
[![es](https://img.shields.io/badge/lang-es-yellow.svg)](README.es.md)

<img src="./assets/custom-banner.svg" width="100%" alt="Octavio Palacios - Banner Visual CARP" />

<h1 align="center">Octavio Palacios</h1>

**Motores de Riesgo Cuantitativo · Modelos de FP&A Corporativo · Warehouses Analíticos · BI Ejecutivo**

<p align="justify">
Desarrollo motores de modelado financiero reproducibles y validados con tests automatizados, warehouses analíticos en SQL/DuckDB y simuladores interactivos en <strong>Python</strong>: desde stress testing macroeconómico dual CECL/IFRS 9 y bridges de desvíos multimoneda PVM+FX hasta scorecards de riesgo crediticio y pipelines de ML calibrado.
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
Stack unificado: pipeline con DuckDB, Python y BI
</sub>

<br />

<img src="./assets/carp-divider.svg" width="100%" alt="" />

## 02 · Proyectos en Detalle

### Motores Fundamentales de Finanzas Cuantitativas y Riesgo

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="100%">
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine">01 · Motor de Stress Testing Macroeconómico bajo CECL e IFRS 9</a>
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
        <strong>Problema:</strong> Estimar las provisiones por pérdidas crediticias bajo los marcos contables US GAAP (CECL, ASC 326) e IFRS 9, contemplando el incremento abrupto de provisiones asociado a un aumento significativo del riesgo crediticio (SICR). Conciliar las variaciones trimestrales de la ACL (Allowance for Credit Losses) y evaluar el impacto de distintos escenarios macroeconómicos sobre los resultados bancarios (P&ampL) y los ratios de capital CET1 bajo Basilea III..<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>Python 3.12+</code> · <code>DuckDB</code> · <code>PyArrow/Parquet</code> · <code>statsmodels</code> (9 modelos satélite macro logit-OLS por segmento y target) · <code>SciPy</code> · <code>scikit-learn</code> · transiciones estocásticas de Markov 3x3 para etapas de IFRS 9 · suite de validación OOT (Out-of-Time) inspirada en SR 26-2 y sensibilidad OAT mediante diagramas Tornado · simulador de 4 solapas en <code>Streamlit</code> + <code>Plotly</code> · <code>Ruff</code>.<br /><br />
        <strong>Resultados Verificados</strong> <em>(cartera de 5,000 préstamos por $255.02M en los segmentos Consumer Unsecured, Auto y SME Commercial)</em>:

<ul>   <li><strong>Diferencias de Provisionamiento entre Marcos Contables:</strong> El ECL ponderado a 12 trimestres alcanza <strong>$13.75M (5.39%)</strong> bajo CECL frente a <strong>$12.54M (4.92%)</strong> bajo IFRS 9. Se identifica un incremento de <strong>+$2.89M</strong> en IFRS 9 asociado al efecto cliff de SICR, con ponderaciones de escenarios de 50/35/15 (Base/Adverso/Severo).</li>   <li><strong>Conciliación de ACL e Impacto en el Capital:</strong> Conciliación de <code>ACL Inicial + Provisión - Castigos + Recuperos = ACL Final</code>. Bajo el escenario Severo, el CET1 alcanza un mínimo de <strong>6.07%</strong> (CECL) y <strong>5.32%</strong> (IFRS 9), por debajo del umbral regulatorio de Basilea III (7.0% + CCB).</li>   <li><strong>Validación de Modelos y Análisis de Sensibilidad:</strong> <strong>9/9 PASS</strong> en los controles de diagnóstico de los modelos satélite (MAPE OOT cronológico a 16 trimestres de <code>0.92%-9.52%</code> y todos los VIF macroeconómicos <code>&lt; 5.0</code>). Una variación de ±150 puntos básicos en el desempleo genera un cambio de <strong>$9.20M</strong> en el ECL ponderado bajo CECL y de <strong>584.5 puntos básicos</strong> en el CET1 mínimo bajo el escenario Severo.</li> 
        </ul>
        <a href="https://cecl-macro-stress-engine.streamlit.app/"><img src="./assets/cecl-simulator-preview.es.png" alt="Simulador de Stress Testing CECL e IFRS 9" width="100%" /></a>
        <br /><br />
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine"><img src="https://img.shields.io/badge/Ver%20Repositorio-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Ver Repositorio" /></a>
        <a href="https://github.com/TotoPalacios/cecl-macro-stress-engine/blob/main/src/cecl_macro_stress_engine/validation.py"><img src="https://img.shields.io/badge/Suite%20de%20Validaci%C3%B3n%20MRM-161B22?style=flat-square&logo=python&logoColor=FFFFFF" alt="Suite de Validación" /></a>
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
        <strong>Problema:</strong> Descomponer los desvíos multimoneda (Budget vs. Actual) de ingresos y margen bruto entre efectos operativos exactos y tipo de cambio (FX), integrando el capital de trabajo bajo los 3 estados contables US GAAP (DSO/DPO) con proyecciones por drivers y análisis probabilístico de liquidez.<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>Python 3.13</code> · <code>DuckDB</code> + <code>PyArrow/Parquet</code> (<code>FPAWarehouse</code> con 5 vistas/marts en SQL) · <code>NumPy</code> · <code>Pandas</code> · <code>SciPy</code> (descomposición de Cholesky PSD para shocks correlacionados entre 5 factores) · <code>Streamlit</code> · <code>Plotly</code> · <code>Ruff</code>.<br /><br />
        <strong>Resultados Verificados</strong> <em>(modelo multirregional de 24 meses: US/USD, Brasil/BRL, México/MXN en Marketplace, Payments y Merchant Services)</em>:
        <ul>
          <li><strong>Conciliación Exacta PVM + FX:</strong> Conecta <strong>$422.12M</strong> de Budget con <strong>$421.37M</strong> de Actual (<code>-$0.58M</code> Volumen, <code>+$2.57M</code> Mix, <code>-$0.72M</code> Precio/Take-Rate, <code>-$2.03M</code> FX) con residuo cero (<code>error máx. 1.19e-7 &lt; 1e-6</code>).</li>
          <li><strong>Roll-Forward de Caja US GAAP en 3 Estados:</strong> Respeta las identidades contables mensuales y trimestrales en 24M Actuals (<strong>$121.10M</strong> de EBITDA, <strong>$74.13M</strong> de FCF, <strong>$224.13M</strong> de caja final) y en los escenarios a 18M Base/Upside/Downside (de <strong>$225.09M</strong> a <strong>$328.72M</strong> de caja final).</li>
          <li><strong>Monte Carlo Correlacionado (5,000 Simulaciones) y Tornado:</strong> La simulación vectorizada con Cholesky arroja bandas de caja final a 18M de <strong>P10 $262.21M / P50 $284.62M / P90 $310.30M</strong> (<code>0.0%</code> de probabilidad de caja negativa); los principales drivers Tornado sobre FCF son Take Rate (spread de <strong>$22.89M</strong>), Shock FX (<strong>$19.07M</strong>) y Churn (<strong>$17.59M</strong>).</li>
        </ul>
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow-engine"><img src="https://img.shields.io/badge/Ver%20Repositorio-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Ver Repositorio" /></a>
        <a href="https://github.com/TotoPalacios/fpa-variance-cashflow-engine/blob/main/src/fpa_engine/variance.py"><img src="https://img.shields.io/badge/Bridge%20PVM%2BFX-161B22?style=flat-square&logo=python&logoColor=FFFFFF" alt="Bridge de Desvíos" /></a>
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
        <strong>Problema:</strong> Conectar registros históricos de cuotas de préstamos de consumo y scoring de probabilidad de default (PD) con métricas de Unit Economics ajustadas por supervivencia, roll-rates de mora en cobranzas y políticas de pricing basadas en APR de breakeven.<br /><br />
        <strong>Arquitectura y Stack:</strong> Warehouse en <code>DuckDB</code> + <code>SQL</code> en 4 etapas (25M+ filas crudas -&gt; <strong>9.59M</strong> snapshots por cliente-MOB en <strong>896,019</strong> préstamos), scorecard monotónico WoE/IV en <code>scikit-learn</code> (<code>IV &gt;= 0.02</code>, <code>VIF &lt;= 5.0</code>) y simulador de pricing en <code>Streamlit</code> + <code>Plotly</code>.<br /><br />
        <strong>Resultados Verificados</strong> <em>(Home Credit, 278,220 solicitudes / 55,644 observaciones de holdout)</em>:
        <ul>
          <li>Calibración en holdout: <strong>Brier 0.0707</strong>, pendiente <strong>1.0314</strong>; la tasa de default observada escala de forma monotónica del <strong>1.64%</strong> (D1) al <strong>26.16%</strong> (D10).</li>
          <li>La pérdida esperada crece <strong>&gt;11x</strong> entre deciles, elevando la APR de breakeven del <strong>11.7%</strong> (D1) al <strong>25.7%</strong> (D10), bajo supuestos acotados de 50% EAD / 85% LGD.</li>
          <li>Las matrices de Markov ajustadas por attrition exponen un <strong>quiebre abrupto en el recupero de cobranzas a los 30 días</strong>, apenas las cuentas caen en <code>DPD 31-60</code>.</li>
        </ul>
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine"><img src="https://img.shields.io/badge/Ver%20Repositorio-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Repo" /></a>
        <a href="https://github.com/TotoPalacios/credit-vintage-risk-engine/tree/master/sql"><img src="https://img.shields.io/badge/SQL%20Warehouse%20Marts-161B22?style=flat-square&logo=duckdb&logoColor=FFFFFF" alt="SQL Marts" /></a>
      </td>
      <td valign="top">
        <strong>Problema:</strong> Diagnosticar la concentración de ingresos de sellers de e-commerce, la recurrencia de su actividad y los plazos de acreditación por medio de pago para dimensionar productos de embedded fintech (adelanto de cobros y líneas de capital de trabajo).<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>Python</code> (<code>Pandas</code>), <code>DuckDB</code> + queries analíticas en <code>SQL</code> (window functions, cohortes y análisis de Pareto que generan 6 marts), reporte en <code>Power BI</code> de 3 páginas con modelo estrella (<code>.pbix</code> + <code>.pdf</code>) y <strong>dashboard interactivo en Tableau Public</strong>.<br /><br />
        <strong>Resultados Verificados</strong> <em>(Olist Brazilian E-Commerce Dataset)</em>:
        <ul>
          <li><strong>Concentración de Pareto:</strong> El <strong>17.95%</strong> de los sellers (533) genera el <strong>80%</strong> del GMV (el top 20% concentra el <strong>82.29%</strong>), con una fuerte asimetría entre el GMV promedio (<strong>R$4,451</strong>) y la mediana (<strong>R$846</strong>).</li>
          <li><strong>Perfil de Recurrencia:</strong> Los sellers promedian <strong>5.41 meses activos</strong>, lo que permite definir filtros de scoring para separar picos estacionales de comercios con actividad sostenida.</li>
          <li><strong>Mix de Medios de Pago:</strong> <strong>78.46% Tarjeta de Crédito</strong> vs. <strong>17.96% Boleto</strong>, cuantificando la demanda potencial para adelanto automático de cobros.</li>
        </ul>
        <a href="https://github.com/TotoPalacios/seller-financial-insights"><img src="https://img.shields.io/badge/Ver%20Repositorio-E2211C?style=flat-square&logo=github&logoColor=FFFFFF" alt="Repo" /></a>
        <a href="https://public.tableau.com/app/profile/octavio.palacios/viz/SellerFinancialInsights/ExecutiveOverview"><img src="https://img.shields.io/badge/Dashboard%20Tableau%20Interactivo-0D1117?style=flat-square&logo=tableau&logoColor=E2211C" alt="Tableau" /></a>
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
        <strong>Problema:</strong> Detectar anomalías de comportamiento y precisión de jugadas en partidas Blitz y Rapid de Lichess sin data leakage de jugadores entre folds ni falsos positivos sobre jugadores de alto rating en jugadas forzadas o apuros de tiempo.<br /><br />
        <strong>Arquitectura y Stack:</strong> <code>Python 3.13</code> · <code>Stockfish</code> en paralelo vía <code>ProcessPoolExecutor</code> (<code>MultiPV=2</code>, 40k nodos, caché incremental de PGN) · <code>DuckDB</code> + <code>PyArrow/Parquet</code> · <code>scikit-learn</code> (<code>HistGradientBoosting</code> y <code>LogisticRegression</code> calibrados con Platt bajo <code>StratifiedGroupKFold</code>) · dashboard HTML offline en <code>Plotly</code> (enmascaramiento de PII con SHA-256) · inspector de escritorio multiplataforma en <code>Tkinter</code>.<br /><br />
        <strong>Resultados Verificados</strong> <em>(3,000 partidas baseline out-of-sample en 6 franjas de Elo; 253 perfiles scoreados / 168 etiquetados)</em>:
        <ul>
          <li><strong>Mejora con ML Calibrado:</strong> Eleva la discriminación out-of-fold sin leakage de <strong>0.6436</strong> (ROC-AUC heurístico) a <strong>0.8827 OOF ROC-AUC</strong> (<strong>0.7957 OOF PR-AUC</strong>, <strong>0.1363 Brier</strong>), manteniendo <strong>0.0% de FPR en el grupo de control para <code>HIGH_RISK</code></strong> (0/118).</li>
          <li><strong>Telemetría Robusta y Self-Baselines:</strong> Filtra teoría de apertura (<code>ply &lt;= 16</code>), posiciones ya definidas, jugadas forzadas y apuros de reloj (<code>&lt; 30s</code>), combinando Z-scores transversales ajustados por estadísticos de orden con baselines históricos propios (Mediana/MAD).</li>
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
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0D1117?style=for-the-badge&logo=linkedin&logoColor=FFFFFF&labelColor=161B22)](https://www.linkedin.com/in/palaciosoctavio/)

</div>
