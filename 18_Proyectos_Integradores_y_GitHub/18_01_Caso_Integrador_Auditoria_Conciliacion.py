# Databricks notebook source
# DBTITLE 1,⚡ Portada
# MAGIC %md
# MAGIC # ⚡ Módulo 18 - Notebook 01: Caso Integrador - Auditoría y conciliación
# MAGIC
# MAGIC ## 📊 Proyecto End-to-End de auditoría automatizada
# MAGIC
# MAGIC **Libro:** Saliendo de lo Pandito  
# MAGIC **Módulo:** 18 - Proyectos Integradores y GitHub  
# MAGIC **Duración estimada:** 90 minutos  
# MAGIC **Dificultad:** 🔴 Avanzado  
# MAGIC **Plataforma:** Databricks Free Edition
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎯 Objetivos de aprendizaje
# MAGIC
# MAGIC Al finalizar este notebook serás capaz de:
# MAGIC
# MAGIC ✅ **Desarrollar** un proyecto completo de auditoría  
# MAGIC ✅ **Aplicar** técnicas de conciliación automatizada  
# MAGIC ✅ **Detectar** inconsistencias y anomalías  
# MAGIC ✅ **Generar** reportes ejecutivos  
# MAGIC ✅ **Integrar** Pandas, SQL, PySpark y MLflow
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 📋 Pre-requisitos
# MAGIC
# MAGIC * ✅ Todos los módulos 01-17 completados  
# MAGIC * ⚠️ **Opcional:** Experiencia en auditoría o finanzas (se presenta el caso completo)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎯 ¿Por qué este notebook?
# MAGIC
# MAGIC **El desafío del 100%:**
# MAGIC - La auditoría manual revisa una muestra; el pipeline revisa TODOS los registros
# MAGIC - Z-score, IQR y la Ley de Benford detectan lo que el ojo no ve
# MAGIC - El caso real: auditar las ventas de Los Andes Market de punta a punta
# MAGIC
# MAGIC **Con este notebook:**
# MAGIC - Desarrollas una auditoría end-to-end
# MAGIC - Concilias libro vs extracto automáticamente
# MAGIC - Detectas anomalías con estadística
# MAGIC - Generas el reporte de hallazgos para dirección
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## ⚠️ Regla de Oro
# MAGIC
# MAGIC > **"Audita todo, investiga lo que se sale de la norma"**
# MAGIC > 
# MAGIC > Al auditar:
# MAGIC > * Z-score mide desviaciones; IQR es robusto a extremos
# MAGIC > * La Ley de Benford revela dígitos inventados
# MAGIC > * Cada hallazgo necesita severidad y responsable
# MAGIC >
# MAGIC > Un hallazgo sin reporte no es auditoría.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 📖 Contenido del notebook
# MAGIC
# MAGIC 1. **Caso de negocio** - Auditoría de ventas  
# MAGIC 2. **Carga y validación** - Datos y completitud  
# MAGIC 3. **Conciliación de registros** - Libro vs extracto  
# MAGIC 4. **Detección de anomalías** - Z-score e IQR  
# MAGIC 5. **Ley de Benford** - Huella del fraude  
# MAGIC 6. **Reporte de hallazgos** - Dashboard ejecutivo

# COMMAND ----------

# DBTITLE 1,💾 Datos del Proyecto
# MAGIC %md
# MAGIC ## 💾 Los datos del proyecto: la población a auditar
# MAGIC
# MAGIC Arranca el primer **proyecto integrador del curso**: cargamos el **dataset oficial de Los Andes Market** como población completa de una auditoría automatizada.
# MAGIC
# MAGIC ### 🔑 Qué hace la siguiente celda
# MAGIC
# MAGIC 1. Carga `ventas_mensuales_mendoza_h3` con `spark.table(...).toPandas()` e importa `scipy` para el análisis estadístico
# MAGIC 2. Imprime la magnitud de la población: registros, sucursales y ventas totales — el alcance del 100% de cobertura
# MAGIC 3. Define `USAR_DATOS_REALES` con fallback
# MAGIC
# MAGIC > 💡 Todo lo aprendido en 17 módulos (Pandas, SQL, PySpark, estadística, MLflow) converge aquí: cada registro de esta tabla será revisado por Z-score, IQR y la Ley de Benford.

# COMMAND ----------

# DBTITLE 1,💾 Cargar Datos Reales
import pandas as pd
import numpy as np
from datetime import datetime

print("💾 CARGANDO DATOS PARA AUDITORÍA")
print("="*70)

CATALOG = "pandito_ds"
SCHEMA = "default"

try:
    df = spark.table(f"{CATALOG}.{SCHEMA}.ventas_mensuales_mendoza_h3").toPandas()
    df['fecha'] = pd.to_datetime(df['fecha'])
    print(f"✅ Datos cargados: {len(df)} registros")
    print(f"   Sucursales: {df['sucursal_id'].nunique()}")
    print(f"   Ventas totales: ${df['ventas'].sum():,.2f}")
    USAR_DATOS_REALES = True
except Exception as e:
    print(f"⚠️  No se pudo cargar: {e}")
    USAR_DATOS_REALES = False

print("\n" + "="*70)

# COMMAND ----------

# DBTITLE 1,📚 Teoría: Auditoría
# MAGIC %md
# MAGIC ## 📚 Teoría: Auditoría Automatizada
# MAGIC
# MAGIC ### 🔍 ¿Qué es Auditoría Automatizada?
# MAGIC
# MAGIC Uso de herramientas de análisis de datos para verificar registros y detectar inconsistencias con cobertura 100%.
# MAGIC
# MAGIC | Manual | Automatizada |
# MAGIC |--------|-------------|
# MAGIC | Muestreo (5-10%) | Cobertura 100% |
# MAGIC | Días/Semanas | Horas |
# MAGIC | Propenso a errores | Preciso y reproducible |
# MAGIC | Reactivo | Proactivo |
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 📊 Técnicas de Auditoría
# MAGIC
# MAGIC **1. Conciliación:** Comparar dos fuentes que deberían coincidir (pd.merge con indicator)
# MAGIC
# MAGIC **2. Detección de Anomalías:** Z-score > 3 o IQR para encontrar outliers
# MAGIC
# MAGIC **3. Ley de Benford:** En datos naturales, el primer dígito sigue una distribución predecible. Desviaciones indican posible fraude.
# MAGIC
# MAGIC **4. Duplicados:** Transacciones idénticas o similares (posible fraude)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 💡 Por qué importa
# MAGIC * ⏱️ Tiempo: de semanas a horas
# MAGIC * 🎯 Precisión: 100% de cobertura
# MAGIC * 🔍 Detección: patrones imposibles manualmente
# MAGIC * 💰 ROI: fraudes detectados valen millones

# COMMAND ----------

# DBTITLE 1,💻 Setup Inicial
import pandas as pd
import numpy as np
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

print("💻 PROYECTO: AUDITORÍA AUTOMATIZADA")
print("="*70)

if USAR_DATOS_REALES:
    # 1. Verificación de integridad
    print("\n1️⃣ INTEGRIDAD DE DATOS:")
    print(f"   Nulos en ventas: {df['ventas'].isnull().sum()}")
    print(f"   Duplicados: {df.duplicated().sum()}")
    print(f"   Registros: {len(df)}")

    # 2. Detección de outliers (Z-score)
    print("\n2️⃣ DETECCIÓN DE ANOMALÍAS (Z-score > 2):")
    z_scores = np.abs(stats.zscore(df['ventas']))
    outliers_z = df[z_scores > 2]
    print(f"   Outliers encontrados: {len(outliers_z)}")
    if len(outliers_z) > 0:
        print(outliers_z[['sucursal_id', 'fecha', 'ventas']].to_string())

    # 3. Detección de outliers (IQR)
    print("\n3️⃣ DETECCIÓN IQR:")
    Q1, Q3 = df['ventas'].quantile([0.25, 0.75])
    IQR = Q3 - Q1
    outliers_iqr = df[(df['ventas'] < Q1 - 1.5*IQR) | (df['ventas'] > Q3 + 1.5*IQR)]
    print(f"   Q1={Q1:.2f}, Q3={Q3:.2f}, IQR={IQR:.2f}")
    print(f"   Outliers IQR: {len(outliers_iqr)}")

    # 4. Estadísticas por sucursal
    print("\n4️⃣ RESUMEN POR SUCURSAL:")
    resumen = df.groupby('sucursal_id')['ventas'].agg(['count', 'sum', 'mean', 'std']).round(2)
    print(resumen)

    # 5. Análisis de tendencias sospechosas
    print("\n5️⃣ VARIACIONES MENSUALES SOSPECHOSAS:")
    df_sorted = df.sort_values(['sucursal_id', 'fecha'])
    df_sorted['crecimiento_pct'] = df_sorted.groupby('sucursal_id')['ventas'].pct_change() * 100
    sospechosas = df_sorted[abs(df_sorted['crecimiento_pct']) > 50]
    if len(sospechosas) > 0:
        print(f"   Variaciones > 50%: {len(sospechosas)} casos")
        print(sospechosas[['sucursal_id', 'fecha', 'ventas', 'crecimiento_pct']].to_string())
    else:
        print("   No se detectaron variaciones sospechosas")

    print(f"\n✅ Auditoría completada: {len(df)} registros analizados")
else:
    print("⚠️  No hay datos reales disponibles")

print("\n" + "="*70)

# COMMAND ----------

# DBTITLE 1,🔍 Teoría: Auditoría avanzada
# MAGIC %md
# MAGIC ## 🔍 Auditoría avanzada de Los Andes Market
# MAGIC
# MAGIC ### 📊 Ley de Benford sobre ventas reales
# MAGIC
# MAGIC La Ley de Benford predice la frecuencia del primer dígito en datos naturales:
# MAGIC
# MAGIC | Primer dígito | Frecuencia esperada |
# MAGIC |---------------|-------------------|
# MAGIC | 1 | 30.1% |
# MAGIC | 2 | 17.6% |
# MAGIC | 3 | 12.5% |
# MAGIC | ... | ... |
# MAGIC | 9 | 4.6% |
# MAGIC
# MAGIC Desviaciones significativas = posible manipulación.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 💡 Conciliación simulada
# MAGIC
# MAGIC Podemos simular una conciliación entre dos fuentes:
# MAGIC * Fuente A: `ventas_mensuales_mendoza_h3` (sistema de ventas)
# MAGIC * Fuente B: copia con ruido (sistema contable)
# MAGIC
# MAGIC ```python
# MAGIC pd.merge(df_A, df_B, how='outer', indicator=True)
# MAGIC # _merge = 'both' (coinciden), 'left_only' (solo ventas), 'right_only' (solo contable)
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,🔍 Práctica: Auditoría avanzada
import pandas as pd
import numpy as np
from scipy import stats
import plotly.express as px
import warnings
warnings.filterwarnings('ignore')

print("🔍 AUDITORÍA AVANZADA DE LOS ANDES MARKET")
print("="*70)

if USAR_DATOS_REALES:
    print("\n1️⃣  LEY DE BENFORD SOBRE VENTAS REALES")
    print("-"*70)

    # Primer dígito de cada valor de ventas
    ventas_positivas = df[df['ventas'] > 0]['ventas'].copy()
    primeros_digitos = ventas_positivas.astype(int).astype(str).str[0].astype(int)

    # Frecuencia observada
    obs = primeros_digitos.value_counts(normalize=True).sort_index()

    # Frecuencia esperada (Ley de Benford)
    benford = pd.Series({d: np.log10(1 + 1/d) for d in range(1, 10)})

    comparacion = pd.DataFrame({
        'Observado_%': (obs * 100).round(2),
        'Benford_%': (benford * 100).round(2),
    })
    comparacion['Desviacion'] = (comparacion['Observado_%'] - comparacion['Benford_%']).round(2)
    print("\n   Comparación primer dígito vs Ley de Benford:")
    print(comparacion)

    # Chi-cuadrado
    obs_counts = primeros_digitos.value_counts().sort_index()
    expected_counts = benford * len(primeros_digitos)
    chi2, p_value = stats.chisquare(obs_counts, expected_counts)
    print(f"\n   Chi-cuadrado: {chi2:.2f} | p-value: {p_value:.4f}")
    if p_value < 0.05:
        print("   ⚠️  Desviación significativa — posible anomalía")
    else:
        print("   ✅ Datos consistentes con Ley de Benford")

    fig = px.bar(comparacion.reset_index(), x='index', y=['Observado_%', 'Benford_%'],
                 barmode='group', title='Ley de Benford vs Ventas Observadas',
                 labels={'index': 'Primer Dígito', 'value': 'Frecuencia (%)'},
                 template='plotly_white')
    fig.show()

    print("\n" + "="*70)
    print("\n2️⃣  CONCILIACIÓN SIMULADA: Ventas vs Contable")
    print("-"*70)

    # Simular fuente contable con ruido
    np.random.seed(42)
    df_contable = df[['sucursal_id', 'fecha', 'ventas']].copy()
    df_contable['ventas_contable'] = df_contable['ventas'] * (1 + np.random.normal(0, 0.02, len(df_contable)))
    df_contable['ventas_contable'] = df_contable['ventas_contable'].round(2)

    # Conciliar
    df_merge = pd.merge(
        df[['sucursal_id', 'fecha', 'ventas']],
        df_contable[['sucursal_id', 'fecha', 'ventas_contable']],
        on=['sucursal_id', 'fecha'],
        how='outer',
        indicator=True
    )

    df_merge['diferencia'] = (df_merge['ventas'] - df_merge['ventas_contable']).round(2)
    df_merge['diff_pct'] = (abs(df_merge['diferencia']) / df_merge['ventas'] * 100).round(3)

    print(f"\n   Total registros: {len(df_merge)}")
    print(f"   Coincidentes (_merge='both'): {(df_merge['_merge']=='both').sum()}")
    print(f"   Solo ventas: {(df_merge['_merge']=='left_only').sum()}")
    print(f"   Solo contable: {(df_merge['_merge']=='right_only').sum()}")

    no_conciliadas = df_merge[(df_merge['diff_pct'] > 0.5) & (df_merge['_merge']=='both')]
    print(f"\n   Diferencias > 0.5%: {len(no_conciliadas)}")
    if len(no_conciliadas) > 0:
        print(no_conciliadas[['sucursal_id', 'fecha', 'ventas', 'ventas_contable', 'diferencia', 'diff_pct']].head(10))

    print("\n" + "="*70)
    print("\n3️⃣  REPORTE EJECUTIVO DE AUDITORÍA")
    print("-"*70)

    # Clasificar severidad
    df_audit = df.copy()
    z = np.abs(stats.zscore(df_audit['ventas']))
    df_audit['severidad'] = 'Normal'
    df_audit.loc[z > 2, 'severidad'] = 'Moderada'
    df_audit.loc[z > 3, 'severidad'] = 'Crítica'

    hallazgos = df_audit[df_audit['severidad'] != 'Normal']

    print(f"\n   📊 REPORTE DE AUDITORÍA — LOS ANDES MARKET")
    print(f"   {'='*50}")
    print(f"   Registros auditados: {len(df_audit):,}")
    print(f"   Registros normales: {(df_audit['severidad']=='Normal').sum()}")
    print(f"   Hallazgos moderados: {(df_audit['severidad']=='Moderada').sum()}")
    print(f"   Hallazgos críticos: {(df_audit['severidad']=='Crítica').sum()}")
    print(f"   Tasa de anomalías: {(df_audit['severidad']!='Normal').sum()/len(df_audit)*100:.1f}%")
    print(f"   Cobertura: 100% ({len(df_audit)} de {len(df_audit)} registros)")
    if len(hallazgos) > 0:
        print(f"\n   Top hallazgos por severidad:")
        print(hallazgos[['sucursal_nombre', 'fecha', 'ventas', 'severidad']].sort_values('ventas', ascending=False).head(10))
else:
    print("⚠️  No hay datos reales disponibles")

print("\n" + "="*70)

# COMMAND ----------

# DBTITLE 1,🎓 Conclusiones
# MAGIC %md
# MAGIC ## 🎓 Conclusiones del notebook 18_01
# MAGIC
# MAGIC ### ✅ Lo que aprendiste
# MAGIC
# MAGIC 1. **Auditoría automatizada — cobertura 100%:**
# MAGIC    - De muestreo manual (5-10%) a análisis completo de todos los registros
# MAGIC    - Reproducible: mismo dataset → mismos hallazgos, sin sesgo humano
# MAGIC    - Tiempo: de semanas a horas con código automatizado
# MAGIC
# MAGIC 2. **Conciliación de registros:**
# MAGIC    - `pd.merge(df_libro, df_banco, how='outer', indicator=True)` — detectar diferencias
# MAGIC    - `_merge` column: `both` (coinciden), `left_only` (solo libro), `right_only` (solo banco)
# MAGIC    - Tolerancia de diferencias: absoluta ($1) y porcentual (0.5%)
# MAGIC
# MAGIC 3. **Detección de anomalías:**
# MAGIC    - **Z-score:** `np.abs(stats.zscore(df['ventas'])) > 2` — desviaciones estándar
# MAGIC    - **IQR:** `Q1 - 1.5×IQR` a `Q3 + 1.5×IQR` — rango intercuartílico
# MAGIC    - **Variaciones sospechosas:** `pct_change() > 50%` — saltos mensuales atípicos
# MAGIC
# MAGIC 4. **Ley de Benford para fraude:**
# MAGIC    - En datos naturales, el primer dígito sigue una distribución predecible
# MAGIC    - 1 aparece ~30% de las veces, 9 solo ~5%
# MAGIC    - Desviaciones significativas = posible manipulación o fraude
# MAGIC
# MAGIC 5. **Reporte ejecutivo integrado:**
# MAGIC    - KPIs de auditoría: registros analizados, anomalías detectadas, tasa de conciliación
# MAGIC    - Dashboard con hallazgos clasificados por severidad
# MAGIC    - Exportar partidas no conciliadas para investigación manual
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 🎯 Reglas de Oro
# MAGIC
# MAGIC 👉 **Regla #1: Auditoría 100% de cobertura, no muestreo**
# MAGIC ```python
# MAGIC # MALO: auditar solo una muestra aleatoria
# MAGIC muestra = df.sample(frac=0.1)  # 10% de los registros
# MAGIC auditar(muestra)  # 90% sin revisar
# MAGIC
# MAGIC # BUENO: analizar todos los registros
# MAGIC z_scores = np.abs(stats.zscore(df['ventas']))
# MAGIC outliers = df[z_scores > 2]  # 100% de cobertura
# MAGIC print(f"Outliers: {len(outliers)} de {len(df)} registros")
# MAGIC ```
# MAGIC
# MAGIC 👉 **Regla #2: Combinar Z-score e IQR para detectar outliers**
# MAGIC ```python
# MAGIC # MALO: solo Z-score (sensible a valores extremos que distorsionan media)
# MAGIC outliers = df[np.abs(stats.zscore(df['ventas'])) > 2]
# MAGIC
# MAGIC # BUENO: combinar ambos métodos para mayor robustez
# MAGIC outliers_z = df[np.abs(stats.zscore(df['ventas'])) > 2]
# MAGIC Q1, Q3 = df['ventas'].quantile([0.25, 0.75])
# MAGIC IQR = Q3 - Q1
# MAGIC outliers_iqr = df[(df['ventas'] < Q1 - 1.5*IQR) | (df['ventas'] > Q3 + 1.5*IQR)]
# MAGIC outliers_total = pd.concat([outliers_z, outliers_iqr]).drop_duplicates()
# MAGIC ```
# MAGIC
# MAGIC 👉 **Regla #3: Documentar hallazgos con severidad clasificada**
# MAGIC ```python
# MAGIC # MALO: lista de anomalías sin contexto ni prioridad
# MAGIC print(outliers[['sucursal_id', 'ventas']])  # No accionable
# MAGIC
# MAGIC # BUENO: clasificar por severidad para priorizar investigación
# MAGIC df['severidad'] = 'Normal'
# MAGIC df.loc[np.abs(stats.zscore(df['ventas'])) > 2, 'severidad'] = '⚠️ Moderada'
# MAGIC df.loc[np.abs(stats.zscore(df['ventas'])) > 3, 'severidad'] = '🔴 Crítica'
# MAGIC hallazgos = df[df['severidad'] != 'Normal'].sort_values('ventas', ascending=False)
# MAGIC print(hallazgos[['sucursal_id', 'fecha', 'ventas', 'severidad']])
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 📊 Guía de Decisión
# MAGIC
# MAGIC | Situación | Método |
# MAGIC |-----------|--------|
# MAGIC | Conciliar dos fuentes | `pd.merge(df1, df2, how='outer', indicator=True)` |
# MAGIC | Detectar outliers estadísticos | `np.abs(stats.zscore(df['col'])) > 2` |
# MAGIC | Detectar outliers robustos | IQR: `Q1 - 1.5×IQR` a `Q3 + 1.5×IQR` |
# MAGIC | Variaciones sospechosas mensuales | `df.groupby('sucursal')['ventas'].pct_change() > 50%` |
# MAGIC | Posible fraude (primer dígito) | Ley de Benford: comparar frecuencia observada vs esperada |
# MAGIC | Duplicados exactos | `df.duplicated().sum()` |
# MAGIC | Duplicados por clave | `df.duplicated(subset=['fecha', 'sucursal_id']).sum()` |
# MAGIC | Nulos por columna | `df.isnull().sum()` |
# MAGIC | Reporte de hallazgos | Clasificar por severidad (Normal/Moderada/Crítica) |
# MAGIC | Exportar partidas no conciliadas | `df_no_conciliado.to_csv('hallazgos.csv')` |
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC <div style="background: linear-gradient(90deg, #2563eb 0%, #60a5fa 100%); padding: 20px; border-radius: 10px; color: white; text-align: center;">
# MAGIC   <h3>🔍 ¡Auditoría y conciliación automatizada dominada!</h3>
# MAGIC   <p><i>"La auditoría automatizada no reemplaza al auditor: le da superpoderes para ver lo que ningún ojo humano podría."</i></p>
# MAGIC </div>