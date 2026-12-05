# 📅 Cronograma de Capacitación — 30 Encuentros de 2 Horas

### Material: «Saliendo de lo Pandito — 1º Ed.»
### Analítica de Datos para Negocios con Databricks Free Edition & Genie Code

---

## 📋 Información General

| Concepto | Detalle |
|---|---|
| **Duración total** | 60 horas (30 encuentros × 2 horas) |
| **Modalidad** | Presencial o virtual con Databricks Free Edition |
| **Días** | Sábados |
| **Horario** | 10:00 a 12:00 hs |
| **Inicio** | Sábado 3 de abril de 2027 |
| **Fin** | Sábado 27 de noviembre de 2027 |
| **Frecuencia** | Semanal — con receso en julio (13 encuentros abr–jun + 17 encuentros ago–nov) |
| **Requisitos** | Cuenta de Databricks Free Edition (gratuita), navegador web |
| **Audiencia** | Profesionales de Ciencias Económicas, analistas de negocios, emprendedores |
| **Enfoque** | 70% práctica (notebooks) · 30% teoría |
| **Evaluación** | 3 proyectos integradores (encuentros 12, 21 y 30) |

---

## 🗺️ Vista General del Cronograma

| # | Fecha | Módulo(s) | Tema Central |
|---|---|---|---|
| 1 | 03/04/2027 | 01 | Setup: Databricks + Git + primeros pasos |
| 2 | 10/04/2027 | 01 | Python en Databricks: estructuras de control y entorno interactivo |
| 3 | 17/04/2027 | 02 | Genie Code: qué es, prompts efectivos y debugging |
| 4 | 24/04/2027 | 02 | Genie Code: generación de código PySpark/SQL + preparación de datos |
| 5 | 01/05/2027 | 03 | Pandas: Series, DataFrames e ingesta de archivos |
| 6 | 08/05/2027 | 03 | Pandas: indexación, filtrado y operaciones basales |
| 7 | 15/05/2027 | 04 | Limpieza: valores faltantes, imputación y texto |
| 8 | 22/05/2027 | 04 | Limpieza: depuración de maestros y tratamiento de outliers |
| 9 | 29/05/2027 | 05 | Reshaping: merge, join y conciliación bancaria |
| 10 | 05/06/2027 | 05 | Reshaping: conciliación automática, pivot tables y multinivel |
| 11 | 12/06/2027 | 06 | Agregaciones: GroupBy y KPIs financieros |
| 12 | 19/06/2027 | 06 | Agregaciones: ARPU, Churn Rate y agregaciones compuestas 📌 *
| 13 | 26/06/2027 | 07 | Series de tiempo: resampling y ventanas móviles |
| 14 | 07/08/2027 | 07 | Series de tiempo: deflación IPC, CAGR, forecasting y descomposición |
| 15 | 14/08/2027 | 08 | Plotly: introducción, express y waterfall P&L |
| 16 | 21/08/2027 | 08 | Heatmaps, dashboards AI/BI y construcción en Databricks 📌 *
| 17 | 28/08/2027 | 09 | GeoPandas: GeoDataFrames, CRS y spatial joins |
| 18 | 04/09/2027 | 10 | Uber H3: indexación, agregación espacial y optimización |
| 19 | 11/09/2027 | 11 | PySpark Core: SparkSession, arquitectura y transformaciones lazy |
| 20 | 18/09/2027 | 12 | PySpark: transformación avanzada, operaciones de columnas y joins |
| 21 | 25/09/2027 | 13 | Performance Spark: caching, data skew y AQE 📌 *
| 22 | 02/10/2027 | 14 | SQL Editor: primeras consultas y agregaciones (GROUP BY, CASE WHEN) |
| 23 | 09/10/2027 | 14 | SQL: JOINs, subconsultas, CTEs y Unity Catalog |
| 24 | 16/10/2027 | 15 | Delta Lake: PySpark SQL, window functions y time travel |
| 25 | 23/10/2027 | 15 | Optimización Catalyst, partitioning y ETL pipeline |
| 26 | 30/10/2027 | 16 | Genie Spaces y Dashboards AI/BI Lakeview |
| 27 | 06/11/2027 | 16 | Genie Code avanzado y ETL automatizado con Unity Catalog |
| 28 | 13/11/2027 | 17 | MLflow: experimentos, regresión y clasificación (churn) |
| 29 | 20/11/2027 | 17 | Clustering, model registry y deep learning |
| 30 | 27/11/2027 | 18 | Proyectos integradores y portafolio GitHub 📌 |

> 📌 = Encuentro con evaluación / proyecto integrador

---

## 📖 Detalle por Encuentro

---

### Encuentro 1 — Sábado 03/04/2027 — Setup: Databricks Free Edition + Git

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 3 de abril de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 01 — Entorno Databricks Free Edition & GitHub |
| **Notebooks** | `01_01_Configuracion_Databricks_y_Git` |
| **Objetivos** | Crear cuenta en Databricks Free Edition, clonar el repositorio, verificar compute serverless |
| **Actividades** | |
| 0:00–0:20 | Bienvenida, presentación del curso y objetivos generales |
| 0:20–0:50 | Creación de cuenta en Databricks Free Edition (paso a paso) |
| 0:50–1:20 | Clonado del repositorio desde GitHub vía Databricks Repos |
| 1:20–1:50 | Exploración del workspace, carpetas y estructura del libro |
| 1:50–2:00 | Verificación de compute serverless y primer notebook |
| **Entregable** | Cuenta activa + repositorio clonado |

---

### Encuentro 2 — Sábado 10/04/2027 — Python en Databricks: Estructuras de Control y Entorno Interactivo

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 10 de abril de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 01 — Entorno Databricks Free Edition & GitHub |
| **Notebooks** | `01_02_Introduccion_a_Python_en_Databricks`, `01_03_Estructuras_Control_y_Funciones`, `01_04_Entorno_Interactivo_Jupyter_Notebooks` |
| **Objetivos** | Escribir código Python básico, usar estructuras de control y dominar el entorno interactivo de notebooks |
| **Actividades** | |
| 0:00–0:35 | Python en Databricks: variables, tipos, operaciones básicas |
| 0:35–1:10 | Estructuras de control: if/else, for, while, funciones |
| 1:10–1:40 | Entorno interactivo: celdas, magic commands, display() |
| 1:40–2:00 | Ejercicio práctico: primer script Python en notebook |
| **Entregable** | Notebook con ejercicios de Python |

---

### Encuentro 3 — Sábado 17/04/2027 — Genie Code: Qué es, Prompts Efectivos y Debugging

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 17 de abril de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 02 — Guía Rápida Genie Code |
| **Notebooks** | `02_01_Que_es_Genie_Code`, `02_02_Prompts_Efectivos_Analisis_Datos`, `02_03_Debugging_Asistido_IA` |
| **Objetivos** | Conocer Genie Code, formular prompts efectivos y depurar errores con IA |
| **Actividades** | |
| 0:00–0:30 | ¿Qué es Genie Code? Demostración y capacidades |
| 0:30–1:10 | Biblioteca de prompts por industria (Finanzas, Retail, Ciencias Económicas) |
| 1:10–1:45 | Debugging asistido por IA: análisis de errores comunes |
| 1:45–2:00 | Práctica: escribir 3 prompts propios y evaluar resultados |
| **Entregable** | 3 prompts documentados con resultados obtenidos |

---

### Encuentro 4 — Sábado 24/04/2027 — Genie Code: Generación de Código PySpark/SQL + Preparación de Datos

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 24 de abril de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 02 — Guía Rápida Genie Code |
| **Notebooks** | `02_04_Generacion_Codigo_PySpark_SQL`, `02_05_Preparacion_Datos_Empresariales` |
| **Objetivos** | Generar código PySpark/SQL desde lenguaje natural y preparar datos empresariales con Genie Code |
| **Actividades** | |
| 0:00–0:50 | Generación de código PySpark y SQL desde lenguaje natural |
| 0:50–1:40 | Preparación de datos empresariales asistida por Genie Code |
| 1:40–2:00 | Ejercicio integrador: generar y ejecutar un pipeline desde un prompt |
| **Entregable** | Pipeline generado por Genie Code y ejecutado |

---

### Encuentro 5 — Sábado 01/05/2027 — Pandas: Series, DataFrames e Ingesta de Archivos

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 1 de mayo de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 03 — Pandas Fundamentos |
| **Notebooks** | `03_01_Estructuras_Series_DataFrames`, `03_02_Ingesta_Lectura_Archivos`, `03_03_Indexacion_loc_iloc` |
| **Objetivos** | Crear Series y DataFrames, ingerir archivos CSV/Excel/JSON e indexar con `loc`/`iloc` |
| **Actividades** | |
| 0:00–0:35 | Series y DataFrames: creación, atributos, dtypes |
| 0:35–1:15 | Ingesta de archivos CSV, Excel y JSON con `read_csv`, `read_excel` |
| 1:15–2:00 | Indexación con `loc` y `iloc`: selección por etiqueta y posición |
| **Entregable** | DataFrame creado desde dataset del repositorio |

---

### Encuentro 6 — Sábado 08/05/2027 — Pandas: Filtrado Booleano y Operaciones Basales

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 8 de mayo de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 03 — Pandas Fundamentos |
| **Notebooks** | `03_04_Filtrado_Booleano_Contable`, `03_05_Operaciones_Basales_DataFrames` |
| **Objetivos** | Filtrar con booleanos aplicados a casos contables y realizar operaciones basales sobre DataFrames |
| **Actividades** | |
| 0:00–0:50 | Filtrado booleano aplicado a casos contables (mayor, menor, entre) |
| 0:50–1:30 | Operaciones basales: aritmética entre columnas, `assign`, `astype` |
| 1:30–2:00 | Ejercicio integrador: filtrar y transformar un libro mayor |
| **Entregable** | Notebook con análisis de libro mayor filtrado |

---

### Encuentro 7 — Sábado 15/05/2027 — Limpieza: Valores Faltantes, Imputación y Texto

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 15 de mayo de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 04 — Limpieza y Preparación de Datos |
| **Notebooks** | `04_01_Valores_Faltantes_y_Duplicados`, `04_02_Imputacion_Estadistica_y_Metodos`, `04_03_Transformacion_Cadenas_Texto` |
| **Objetivos** | Detectar y tratar valores faltantes, imputar estadísticamente y limpiar cadenas de texto |
| **Actividades** | |
| 0:00–0:35 | Detección de NaN, `isna`, `dropna`, `fillna` y duplicados |
| 0:35–1:10 | Imputación: media, mediana, forward-fill, interpolación |
| 1:10–1:45 | Transformación de texto: `str.replace`, `str.extract`, `str.upper/lower` |
| 1:45–2:00 | Práctica: limpiar un dataset de clientes con campos sucios |
| **Entregable** | Dataset limpio con reporte de transformaciones |

---

### Encuentro 8 — Sábado 22/05/2027 — Limpieza: Depuración de Maestros y Tratamiento de Outliers

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 22 de mayo de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 04 — Limpieza y Preparación de Datos |
| **Notebooks** | `04_04_Depuracion_Maestros_Clientes`, `04_05_Tratamiento_Outliers_y_Formato` |
| **Objetivos** | Depurar maestros de clientes y tratar outliers con métodos estadísticos |
| **Actividades** | |
| 0:00–0:50 | Depuración de maestros: normalización de nombres, RFC/CUIT, direcciones |
| 0:50–1:40 | Outliers: método IQR, z-score, winsorización; formato de fechas y montos |
| 1:40–2:00 | Ejercicio: depurar un dataset de clientes completo |
| **Entregable** | Maestro de clientes depurado y formateado |

---

### Encuentro 9 — Sábado 29/05/2027 — Reshaping: Merge, Join y Conciliación Bancaria

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 29 de mayo de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 05 — Reshaping y Conciliaciones |
| **Notebooks** | `05_01_Merge_Join_Conciliacion_Bancaria`, `05_02_Conciliacion_Automatica_Libro_Extracto` |
| **Objetivos** | Realizar merge/join para conciliación bancaria y automatizar el matching de transacciones |
| **Actividades** | |
| 0:00–0:50 | Merge y join: `inner`, `left`, `outer`; conciliación bancaria básica |
| 0:50–1:40 | Conciliación automática: matching por monto y fecha, asientos de ajuste |
| 1:40–2:00 | Ejercicio: conciliar extracto bancario vs libro mayor |
| **Entregable** | Conciliación bancaria con diferencias identificadas |

---

### Encuentro 10 — Sábado 05/06/2027 — Reshaping: Conciliación Automática, Pivot Tables y Multinivel

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 5 de junio de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 05 — Reshaping y Conciliaciones |
| **Notebooks** | `05_03_Pivot_Tables_y_Melt`, `05_04_Estructuras_Multinivel_P&L` |
| **Objetivos** | Reestructurar datos con pivot/melt y manejar estructuras multinivel tipo P&L |
| **Actividades** | |
| 0:00–0:50 | Pivot tables y melt: reshape de largo a ancho y viceversa |
| 0:50–1:40 | Estructuras multinivel (MultiIndex) aplicadas a estados de resultados (P&L) |
| 1:40–2:00 | Ejercicio: construir un P&L con MultiIndex |
| **Entregable** | P&L reestructurado con pivot table multinivel |

---

### Encuentro 11 — Sábado 12/06/2027 — Agregaciones: GroupBy y KPIs Financieros

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 12 de junio de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 06 — Agregaciones y Métricas KPI |
| **Notebooks** | `06_01_GroupBy_y_Operaciones_Grupales`, `06_02_Calculo_Margen_Bruto_y_EBITDA` |
| **Objetivos** | Dominar `groupby` y calcular KPIs financieros: margen bruto, EBITDA |
| **Actividades** | |
| 0:00–0:50 | GroupBy: `agg`, `transform`, `filter`, múltiples columnas |
| 0:50–1:30 | Cálculo de margen bruto, EBITDA, márgenes operativos por segmento |
| 1:30–2:00 | Ejercicio: dashboard de KPIs financieros por línea de negocio |
| **Entregable** | Tabla de KPIs financieros por segmento |

---

### Encuentro 12 — Sábado 19/06/2027 — Agregaciones: ARPU, Churn Rate y Agregaciones Compuestas 📌

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 19 de junio de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 06 — Agregaciones y Métricas KPI |
| **Notebooks** | `06_03_Metricas_ARPU_y_Churn_Rate`, `06_04_Agregaciones_Compuestas_agg` |
| **Objetivos** | Calcular ARPU, Churn Rate y dominar agregaciones compuestas con `agg` |
| **Actividades** | |
| 0:00–0:40 | Métricas SaaS: ARPU, CAC, LTV, Churn Rate |
| 0:40–1:20 | Agregaciones compuestas con `agg`: múltiples funciones a la vez |
| 1:20–2:00 | **Evaluación 1**: calcular KPIs financieros sobre dataset propio |
| **Entregable** | Tabla de KPIs con ARPU, Churn Rate y agregaciones (evaluación) |

---

### Encuentro 13 — Sábado 26/06/2027 — Series de Tiempo: Resampling y Ventanas Móviles

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 26 de junio de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 07 — Series de Tiempo Financieras |
| **Notebooks** | `07_01_Resampling_y_Ventanas_Moviles`, `07_02_Deflactacion_IPC_y_CAGR` |
| **Objetivos** | Aplicar resampling y ventanas móviles, y deflactar series con IPC/CAGR |
| **Actividades** | |
| 0:00–0:50 | Resampling: diario → mensual, ventanas móviles (`rolling`), expansión (`expanding`) |
| 0:50–1:40 | Deflación con IPC: valor presente vs valor nominal, CAGR |
| 1:40–2:00 | Práctica: media móvil de 12 meses sobre serie de ventas |
| **Entregable** | Serie temporal con media móvil y valores deflactados |

---

### Encuentro 14 — Sábado 07/08/2027 — Series de Tiempo: Forecasting y Descomposición Estacional

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 7 de agosto de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 07 — Series de Tiempo Financieras |
| **Notebooks** | `07_03_Forecasting_y_Prediccion_Ventas`, `07_04_Descomposicion_Estacional_y_Tendencias` |
| **Objetivos** | Proyectar ventas con métodos de forecasting y descomponer estacionalidad |
| **Actividades** | |
| 0:00–0:50 | Forecasting: métodos ingenuo, promedio móvil, regresión lineal |
| 0:50–1:40 | Descomposición estacional: tendencia, estacionalidad, residuo (modelo aditivo) |
| 1:40–2:00 | Práctica: pronosticar ventas del próximo trimestre |
| **Entregable** | Pronóstico de ventas + descomposición estacional |

---

### Encuentro 15 — Sábado 14/08/2027 — Plotly: Introducción, Express y Waterfall P&L

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 14 de agosto de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 08 — Visualización con Plotly y Databricks Dashboards |
| **Notebooks** | `08_01_Plotly_y_Databricks_Dashboards`, `08_02_Plotly_Express_Scatter_Bar_Line`, `08_03_Waterfall_Chart_P&L` |
| **Objetivos** | Crear visualizaciones interactivas con Plotly Express y gráficos waterfall para P&L |
| **Actividades** | |
| 0:00–0:25 | Introducción a Plotly y Databricks Dashboards |
| 0:25–0:55 | Plotly Express: scatter, bar, line con facetas y colores |
| 0:55–2:00 | Waterfall chart: visualización de P&L de ingresos a utilidad neta |
| **Entregable** | Gráficos Plotly Express + waterfall P&L |

---

### Encuentro 16 — Sábado 21/08/2027 — Heatmaps, Dashboards AI/BI y Construcción en Databricks 📌

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 21 de agosto de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 08 — Visualización con Plotly y Databricks Dashboards |
| **Notebooks** | `08_04_Heatmaps_Correlacion_y_Riesgo`, `08_05_Construccion_Databricks_Dashboards` |
| **Objetivos** | Crear heatmaps de correlación/riesgo y construir dashboards nativos en Databricks |
| **Actividades** | |
| 0:00–0:40 | Heatmaps de correlación entre variables financieras, mapas de riesgo |
| 0:40–1:20 | Construcción de dashboards nativos en Databricks (Lakeview) |
| 1:20–2:00 | **Evaluación 2**: crear un dashboard con 3 gráficos sobre dataset propio |
| **Entregable** | Dashboard interactivo con Plotly (evaluación) |

---

### Encuentro 17 — Sábado 28/08/2027 — GeoPandas: GeoDataFrames, CRS y Spatial Joins

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 28 de agosto de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 09 — Analítica Geoespacial con GeoPandas |
| **Notebooks** | `09_01_Analitica_Geoespacial_GeoPandas`, `09_02_GeoDataFrames_CRS_Shapefiles`, `09_03_Spatial_Joins_y_Buffers_Comerciales` |
| **Objetivos** | Trabajar con GeoDataFrames, CRS, shapefiles y realizar spatial joins |
| **Actividades** | |
| 0:00–0:35 | GeoPandas: instalación, GeoSeries, GeoDataFrame, mapas básicos |
| 0:35–1:15 | GeoDataFrames: CRS (sistemas de coordenadas), lectura de shapefiles |
| 1:15–2:00 | Spatial joins: cruzar puntos con polígonos, buffers comerciales |
| **Entregable** | Spatial join de sucursales vs zonas comerciales |

---

### Encuentro 18 — Sábado 04/09/2027 — Uber H3: Indexación, Agregación Espacial y Optimización

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 4 de septiembre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 10 — Indexación Hexagonal (Uber H3) |
| **Notebooks** | `10_01_Indexacion_Hexagonal_Uber_H3`, `10_02_Agregacion_Espacial_Resoluciones_H3`, `10_03_Mapas_Densidad_y_Optimizacion_Sucursales` |
| **Objetivos** | Usar indexación H3, agregar datos espacialmente y optimizar ubicación de sucursales |
| **Actividades** | |
| 0:00–0:35 | Uber H3: indexación hexagonal, conversión lat/lng → H3, resoluciones |
| 0:35–1:15 | Agregación espacial por celdas H3 a diferentes resoluciones |
| 1:15–2:00 | Mapas de densidad y optimización de ubicación de sucursales |
| **Entregable** | Mapa de densidad H3 + análisis de optimización |

---

### Encuentro 19 — Sábado 11/09/2027 — PySpark Core: SparkSession, Arquitectura y Transformaciones Lazy

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 11 de septiembre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 11 — PySpark Core y SparkSession |
| **Notebooks** | `11_01_PySpark_Core_SparkSession`, `11_02_Arquitectura_Spark_y_DataFrames`, `11_03_Transformaciones_Lazy_y_Acciones` |
| **Objetivos** | Crear SparkSession, entender la arquitectura de Spark y diferenciar transformaciones lazy vs acciones |
| **Actividades** | |
| 0:00–0:35 | PySpark Core: SparkSession, creación de DataFrames desde Pandas, RDD vs DataFrame |
| 0:35–1:10 | Arquitectura Spark: driver, executors, DAG, particiones |
| 1:10–2:00 | Transformaciones lazy (`select`, `filter`, `withColumn`) vs acciones (`show`, `collect`, `count`) |
| **Entregable** | Primer DataFrame en PySpark + pipeline de transformación |

---

### Encuentro 20 — Sábado 18/09/2027 — PySpark: Transformación Avanzada, Columnas y Joins

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 18 de septiembre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 12 — PySpark Transformación Avanzada |
| **Notebooks** | `12_01_PySpark_Transformacion_Avanzada`, `12_02_Operaciones_Columnas_y_Functions`, `12_03_Joins_Distribuidos_y_Broadcast` |
| **Objetivos** | Aplicar transformaciones avanzadas, operaciones de columnas y joins distribuidos |
| **Actividades** | |
| 0:00–0:35 | Transformación avanzada: `when/otherwise`, UDFs, funciones de ventana |
| 0:35–1:10 | Operaciones de columnas: `withColumn`, `withColumnRenamed`, `drop`, funciones SQL nativas |
| 1:10–2:00 | Joins distribuidos: shuffle hash join vs broadcast join, cuándo usar cada uno |
| **Entregable** | Pipeline de transformación PySpark sobre dataset contable |

---

### Encuentro 21 — Sábado 25/09/2027 — Performance Spark: Caching, Data Skew y AQE 📌

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 25 de septiembre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 13 — Performance Spark y Optimización |
| **Notebooks** | `13_01_Caching_Persist_y_Memory_Management`, `13_02_Data_Skew_y_Salting`, `13_03_Adaptive_Query_Execution_y_Broadcast` |
| **Objetivos** | Optimizar memoria con caching/persist, diagnosticar data skew y aprovechar AQE |
| **Actividades** | |
| 0:00–0:35 | Caching y persist: `cache()`, `persist()`, niveles de almacenamiento, `unpersist()` |
| 0:35–1:10 | Data skew: detección, salting como técnica de mitigación |
| 1:10–1:40 | Adaptive Query Execution (AQE): particionado dinámico, broadcast automático |
| 1:40–2:00 | **Evaluación 3**: optimizar una consulta PySpark con caching y AQE |
| **Entregable** | Consulta optimizada con benchmark con/sin cache (evaluación) |

---

### Encuentro 22 — Sábado 02/10/2027 — SQL Editor: Primeras Consultas y Agregaciones

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 2 de octubre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 14 — SQL Editor y Databricks SQL |
| **Notebooks** | `14_01_SQL_Editor_Primeras_Consultas`, `14_02_Agregaciones_GROUP_BY_CASE_WHEN` |
| **Objetivos** | Escribir consultas SQL básicas y agregaciones con GROUP BY y CASE WHEN |
| **Actividades** | |
| 0:00–0:50 | SQL Editor de Databricks: SELECT, WHERE, ORDER BY, LIMIT |
| 0:50–1:40 | Agregaciones: GROUP BY, HAVING, CASE WHEN para clasificación |
| 1:40–2:00 | Práctica: consultar una tabla contable con agregaciones |
| **Entregable** | Consultas SQL con GROUP BY y CASE WHEN |

---

### Encuentro 23 — Sábado 09/10/2027 — SQL: JOINs, Subconsultas, CTEs y Unity Catalog

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 9 de octubre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 14 — SQL Editor y Databricks SQL |
| **Notebooks** | `14_03_JOINs_Subconsultas_CTEs`, `14_04_Vistas_Unity_Catalog_y_Permisos` |
| **Objetivos** | Escribir JOINs, subconsultas, CTEs y gestionar vistas en Unity Catalog |
| **Actividades** | |
| 0:00–0:50 | JOINs (INNER, LEFT, FULL), subconsultas y CTEs (WITH) |
| 0:50–1:40 | Vistas, Unity Catalog: schemas, tablas, permisos y gobernanza |
| 1:40–2:00 | Ejercicio: crear una vista con CTE en Unity Catalog |
| **Entregable** | Consulta SQL con CTE + vista creada en Unity Catalog |

---

### Encuentro 24 — Sábado 16/10/2027 — Delta Lake: PySpark SQL, Window Functions y Time Travel

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 16 de octubre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 15 — Delta Lake, Window Functions y Optimización |
| **Notebooks** | `15_01_PySpark_SQL_Consultas_Declarativas`, `15_02_Window_Functions_Distribuidas`, `15_03_Delta_Lake_ACID_Time_Travel` |
| **Objetivos** | Escribir consultas declarativas, usar window functions y operar Delta Lake con time travel |
| **Actividades** | |
| 0:00–0:35 | PySpark SQL: `spark.sql()`, vistas temporales, consultas declarativas |
| 0:35–1:15 | Window functions: `ROW_NUMBER`, `RANK`, `LAG`, `LEAD`, `SUM OVER` |
| 1:15–2:00 | Delta Lake: ACID, `OPTIMIZE`, `VACUUM`, `DESCRIBE HISTORY`, time travel |
| **Entregable** | Consulta con window functions + query con time travel |

---

### Encuentro 25 — Sábado 23/10/2027 — Optimización Catalyst, Partitioning y ETL Pipeline

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 23 de octubre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 15 — Delta Lake, Window Functions y Optimización |
| **Notebooks** | `15_04_Optimizacion_Catalyst_Partitioning`, `15_05_ETL_Pipeline_Produccion` |
| **Objetivos** | Optimizar consultas con Catalyst y partitioning, y armar un pipeline ETL de producción |
| **Actividades** | |
| 0:00–0:50 | Catalyst Optimizer: plan lógico y físico, `EXPLAIN`, partitioning strategies |
| 0:50–1:40 | ETL pipeline de producción: lectura → transformación → escritura Delta |
| 1:40–2:00 | Práctica: ejecutar un pipeline ETL completo |
| **Entregable** | Pipeline ETL de producción ejecutado |

---

### Encuentro 26 — Sábado 30/10/2027 — Genie Spaces y Dashboards AI/BI Lakeview

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 30 de octubre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 16 — Genie Spaces, Dashboards y ETL |
| **Notebooks** | `16_01_Genie_Spaces_Consultas_Conversacionales`, `16_02_Dashboards_AI_BI_Lakeview` |
| **Objetivos** | Configurar Genie Spaces para consultas conversacionales y construir dashboards AI/BI en Lakeview |
| **Actividades** | |
| 0:00–0:50 | Genie Spaces: consultas conversacionales en lenguaje natural sobre tablas |
| 0:50–1:40 | Dashboards AI/BI Lakeview: widgets, datasets, filtros, encodings |
| 1:40–2:00 | Práctica: crear un dashboard Lakeview sobre datos propios |
| **Entregable** | Genie Space + Dashboard Lakeview publicado |

---

### Encuentro 27 — Sábado 06/11/2027 — Genie Code Avanzado y ETL Automatizado con Unity Catalog

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 6 de noviembre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 16 — Genie Spaces, Dashboards y ETL |
| **Notebooks** | `16_03_Genie_Code_PySpark_SQL_Avanzado`, `16_04_ETL_Automatizado_y_Unity_Catalog` |
| **Objetivos** | Usar Genie Code para pipelines PySpark/SQL avanzados y automatizar ETL con Unity Catalog |
| **Actividades** | |
| 0:00–0:50 | Genie Code avanzado: generación de pipelines PySpark/SQL completos |
| 0:50–1:40 | ETL automatizado con Unity Catalog: catálogos, schemas, tablas gobernadas |
| 1:40–2:00 | Práctica: generar y ejecutar un pipeline ETL con Genie Code |
| **Entregable** | Pipeline ETL automatizado con Unity Catalog |

---

### Encuentro 28 — Sábado 13/11/2027 — MLflow: Experimentos, Regresión y Clasificación (Churn)

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 13 de noviembre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 17 — Machine Learning con MLflow |
| **Notebooks** | `17_01_MLflow_y_Experimentos`, `17_02_Regresion_Prediccion_Ventas`, `17_03_Clasificacion_Churn_Clientes` |
| **Objetivos** | Configurar MLflow, entrenar modelos de regresión y clasificación y registrar experimentos |
| **Actividades** | |
| 0:00–0:30 | MLflow: tracking de experimentos, métricas, parámetros, artefactos |
| 0:30–1:10 | Regresión: predicción de ventas con scikit-learn, evaluación (RMSE, R²) |
| 1:10–2:00 | Clasificación: predicción de churn de clientes, matriz de confusión, AUC |
| **Entregable** | Modelo de churn entrenado y registrado en MLflow |

---

### Encuentro 29 — Sábado 20/11/2027 — Clustering, Model Registry y Deep Learning

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 20 de noviembre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 17 — Machine Learning con MLflow |
| **Notebooks** | `17_04_Clustering_Segmentacion_Clientes`, `17_05_Model_Registry_y_Serving`, `17_06_Deep_Learning_TensorFlow_Keras` |
| **Objetivos** | Segmentar clientes con clustering, registrar modelos en MLflow y explorar deep learning |
| **Actividades** | |
| 0:00–0:35 | Clustering: K-Means para segmentación de clientes, visualización |
| 0:35–1:10 | Model Registry y serving: registro de modelos, versionado, deployment |
| 1:10–2:00 | Deep Learning intro: TensorFlow/Keras, red neuronal simple |
| **Entregable** | Modelo clustering + modelo registrado en MLflow |

---

### Encuentro 30 — Sábado 27/11/2027 — Proyectos Integradores y Portafolio GitHub 📌

| Aspecto | Detalle |
|---|---|
| **Fecha** | Sábado 27 de noviembre de 2027 — 10:00 a 12:00 hs |
| **Módulo** | 18 — Proyectos Integradores & GitHub |
| **Notebooks** | `18_01_Caso_Integrador_Auditoria_Conciliacion`, `18_02_Caso_Integrador_Finanzas_CashFlow`, `18_03_Caso_Integrador_Geoespacial_PySpark`, `18_04_Setup_Portafolio_Oficial_GitHub` |
| **Objetivos** | Completar proyectos integradores de auditoría, finanzas y geoespacial, y publicar portafolio en GitHub |
| **Actividades** | |
| 0:00–0:30 | Proyecto I: Auditoría y conciliación con PySpark |
| 0:30–1:00 | Proyecto II: Cash Flow con PySpark + dashboards |
| 1:00–1:30 | Proyecto III: análisis geoespacial con PySpark + H3 |
| 1:30–1:50 | Setup del portafolio oficial en GitHub: README, estructura, badges |
| 1:50–2:00 | **Evaluación final**: presentación de proyectos y cierre del curso |
| **Entregable** | Portafolio en GitHub con 3 proyectos integradores (evaluación final) |

---

## 📊 Resumen de Distribución por Módulo

| Módulo | Tema | Encuentros | Notebooks | Horas |
|---|---|---|---|---|
| 01 | Entorno Databricks + Python | 1–2 | 4 | 4 |
| 02 | Guía Rápida Genie Code | 3–4 | 5 | 4 |
| 03 | Pandas Fundamentos | 5–6 | 5 | 4 |
| 04 | Limpieza y Preparación | 7–8 | 5 | 4 |
| 05 | Reshaping y Conciliaciones | 9–10 | 4 | 4 |
| 06 | Agregaciones y KPIs | 11–12 | 4 | 4 |
| 07 | Series de Tiempo Financieras | 13–14 | 4 | 4 |
| 08 | Visualización Plotly + Dashboards | 15–16 | 5 | 4 |
| 09 | Analítica Geoespacial GeoPandas | 17 | 3 | 2 |
| 10 | Indexación Hexagonal H3 | 18 | 3 | 2 |
| 11 | PySpark Core | 19 | 3 | 2 |
| 12 | PySpark Transformación Avanzada | 20 | 3 | 2 |
| 13 | Performance Spark | 21 | 3 | 2 |
| 14 | SQL Editor y Databricks SQL | 22–23 | 4 | 4 |
| 15 | Delta Lake y Window Functions | 24–25 | 5 | 4 |
| 16 | Genie Spaces, Dashboards y ETL | 26–27 | 4 | 4 |
| 17 | Machine Learning con MLflow | 28–29 | 6 | 4 |
| 18 | Proyectos Integradores | 30 | 4 | 2 |
| **Total** | | **30** | **70** | **60** |

---

## ✅ Checklist de Evaluación

| Evaluación | Encuentro | Tipo | Descripción |
|---|---|---|---|
| Evaluación 1 | 12 | Práctica | KPIs financieros: ARPU, Churn Rate y agregaciones compuestas |
| Evaluación 2 | 16 | Práctica | Dashboard interactivo con Plotly sobre dataset propio |
| Evaluación 3 | 21 | Práctica | Optimización de consulta PySpark con caching y AQE |
| Evaluación 4 (Final) | 30 | Proyecto | Portafolio GitHub con 3 proyectos integradores |

---

## 💡 Recomendaciones para el Instructor

1. **Preparación previa**: Verificar que todos los alumnos tengan su cuenta de Databricks Free Edition activa antes del encuentro 1.
2. **Ritmo**: Con 30 encuentros hay más tiempo por módulo. Si el grupo va lento en Python/Pandas (módulos 01–03), se puede dedicar más tiempo a ejercicios sin desplazar el cronograma.
3. **Genie Code en todo momento**: Fomentar el uso de Genie Code desde el encuentro 3 en adelante para generar código, depurar y explicar conceptos.
4. **Datasets**: Utilizar los datasets incluidos en `/datasets/raw/` del repositorio para mantener consistencia.
5. **Evaluaciones**: Las 4 evaluaciones son acumulativas — combinan Pandas + PySpark + SQL + visualización.
6. **Portafolio final**: El encuentro 30 deja a cada alumno con un portafolio público en GitHub que puede compartir con empleadores.

---

*Generado a partir del repositorio «Saliendo de lo Pandito» — 18 módulos, 70 notebooks prácticos.*