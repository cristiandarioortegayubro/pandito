# Databricks notebook source
# DBTITLE 1,⚡ Portada
# MAGIC %md
# MAGIC # 🔍 Módulo 07 - Notebook 04: Descomposición estacional y tendencias
# MAGIC
# MAGIC ## 📊 Análisis de componentes de series temporales
# MAGIC
# MAGIC **Libro:** Saliendo de lo Pandito  
# MAGIC **Módulo:** 07 - Series de Tiempo Financieras  
# MAGIC **Duración estimada:** 60 minutos  
# MAGIC **Dificultad:** 🟡 Intermedio  
# MAGIC **Plataforma:** Databricks Free Edition
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎯 Objetivos de aprendizaje
# MAGIC
# MAGIC Al finalizar este notebook serás capaz de:
# MAGIC
# MAGIC ✅ **Descomponer** una serie temporal en componentes  
# MAGIC ✅ **Identificar** tendencia, estacionalidad y residuo  
# MAGIC ✅ **Calcular** índices estacionales  
# MAGIC ✅ **Detectar** estacionalidad en ventas  
# MAGIC ✅ **Ajustar** datos por estacionalidad  
# MAGIC ✅ **Interpretar** resultados para decisiones de negocio
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 📋 Pre-requisitos
# MAGIC
# MAGIC * ✅ Notebooks 07_01 al 07_03 completados  
# MAGIC * ✅ Dominar resampling, rolling y forecasting básico  
# MAGIC * ⚠️ **Opcional:** Conocer statsmodels (se usa seasonal_decompose con guía)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎯 ¿Por qué este notebook?
# MAGIC
# MAGIC **El desafío del ruido:**
# MAGIC - Las ventas mezclan tendencia, estacionalidad y ruido en una sola línea
# MAGIC - Diciembre alto vs enero bajo puede ser solo estacionalidad, no un problema
# MAGIC - Sin descomponer, confundes patrón con anomalía
# MAGIC
# MAGIC **Con este notebook:**
# MAGIC - Descompones la serie en tendencia, estacionalidad y residuo
# MAGIC - Calculas índices estacionales mes por mes
# MAGIC - Ajustas la serie para comparar períodos equivalentes
# MAGIC - Detectas anomalías en los residuos (±2σ)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## ⚠️ Regla de Oro
# MAGIC
# MAGIC > **"Tendencia + estacionalidad + residuo: tres historias distintas"**
# MAGIC > 
# MAGIC > Al descomponer una serie:
# MAGIC > * Descompón antes de interpretar cualquier movimiento
# MAGIC > * El ajuste estacional hace comparables los meses
# MAGIC > * Residuos grandes = algo inusual que investigar
# MAGIC >
# MAGIC > Enero contra diciembre sin ajuste es comparar peras con manzanas.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 📖 Contenido del notebook
# MAGIC
# MAGIC 1. **Componentes** - Tendencia, estacionalidad, residuo  
# MAGIC 2. **Descomposición aditiva** - statsmodels.seasonal_decompose  
# MAGIC 3. **Índices estacionales** - Factor por mes  
# MAGIC 4. **Ajuste estacional** - Eliminar estacionalidad  
# MAGIC 5. **Detección automática** - Identificar patrones  
# MAGIC 6. **Caso integrador** - Análisis completo de ventas

# COMMAND ----------

# DBTITLE 1,⚙️ Instalar statsmodels
# Instalar statsmodels para seasonal_decompose (descomposición de series)
# Ejecutar esta celda antes que el resto si statsmodels no está disponible
%pip install statsmodels

# COMMAND ----------

# DBTITLE 1,💾 Datos del Proyecto
# MAGIC %md
# MAGIC ## 💾 Los datos del proyecto: base para descomposición
# MAGIC
# MAGIC Cargamos el **dataset oficial de Los Andes Market** desde Unity Catalog (`pandito_ds.default.ventas_mensuales_mendoza_h3`): la serie mensual que descompondremos en tendencia, estacionalidad y residuo.
# MAGIC
# MAGIC ### 🔑 Qué hace la siguiente celda
# MAGIC
# MAGIC 1. Carga las 300 ventas mensuales (2019-2023) con `spark.table(...).toPandas()`
# MAGIC 2. Convierte `fecha` a datetime — la descomposición exige una serie ordenada
# MAGIC 3. Define `USAR_DATOS_REALES` con fallback a datos sintéticos
# MAGIC
# MAGIC > 💡 `seasonal_decompose` necesita además una **frecuencia explícita**: en las celdas de práctica la serie se agregará por mes y se fijará con `asfreq('MS')`.

# COMMAND ----------

# DBTITLE 1,💾 Cargar Datos Reales
import pandas as pd
import numpy as np

print("💾 CARGANDO DATOS PARA DESCOMPOSICIÓN")
print("="*70)

CATALOG = "pandito_ds"
SCHEMA = "default"

try:
    df = spark.table(f"{CATALOG}.{SCHEMA}.ventas_mensuales_mendoza_h3").toPandas()
    df['fecha'] = pd.to_datetime(df['fecha'])
    print(f"✅ Datos cargados: {len(df)} registros")
    USAR_DATOS_REALES = True
except Exception as e:
    print(f"⚠️  No se pudo cargar: {e}")
    USAR_DATOS_REALES = False

print("\n" + "="*70)

# COMMAND ----------

# DBTITLE 1,📚 Teoría: Descomposición
# MAGIC %md
# MAGIC ## 📚 Teoría: Descomposición de Series Temporales
# MAGIC
# MAGIC ### 🔍 Componentes de una Serie Temporal
# MAGIC
# MAGIC Toda serie temporal se puede descomponer en:
# MAGIC
# MAGIC ```
# MAGIC Serie = Tendencia + Estacionalidad + Residuo
# MAGIC         
# MAGIC         ↑              ↑              ↑
# MAGIC    Dirección      Patrón que     Lo que queda
# MAGIC    a largo        se repite      (ruido, anomalías)
# MAGIC    plazo          cada N meses
# MAGIC ```
# MAGIC
# MAGIC **Visualización:**
# MAGIC ```
# MAGIC Ventas    =    Tendencia    +    Estacionalidad    +    Residuo
# MAGIC   📈           📈                🔄                    📉
# MAGIC  (real)       (crecimiento)    (patrón anual)        (ruido)
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 📐 Descomposición Aditiva vs Multiplicativa
# MAGIC
# MAGIC **Aditiva:** `Ventas = Tendencia + Estacionalidad + Ruido`
# MAGIC * Útil cuando la estacionalidad es constante en magnitud
# MAGIC
# MAGIC **Multiplicativa:** `Ventas = Tendencia × Estacionalidad × Ruido`
# MAGIC * Útil cuando la estacionalidad crece con la tendencia
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 🔄 Índices Estacionales
# MAGIC
# MAGIC Un índice estacional muestra cuánto above/below del promedio está cada mes:
# MAGIC
# MAGIC | Mes | Índice | Interpretación |
# MAGIC |-----|--------|----------------|
# MAGIC | Ene | 0.85 | 15% por debajo del promedio |
# MAGIC | Jul | 1.20 | 20% por encima del promedio |
# MAGIC | Dic | 1.35 | 35% por encima (alta temporada) |
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 📊 Ajuste Estacional
# MAGIC
# MAGIC ```python
# MAGIC # Eliminar el efecto estacional para ver la tendencia real
# MAGIC ventas_ajustadas = ventas / indice_estacional
# MAGIC # = ventas sin el patrón estacional
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 💡 Por qué importa
# MAGIC
# MAGIC **Descomposición en negocios:**
# MAGIC * 📊 Separar tendencia real de estacionalidad
# MAGIC * 📈 ¿Las ventas crecen o es solo temporada alta?
# MAGIC * 📦 Planificar inventario por estacionalidad
# MAGIC * 🏪 Staffing: más personal en temporada alta
# MAGIC * 📉 Detectar anomalías (residuos grandes = algo inusual)

# COMMAND ----------

# DBTITLE 1,💻 Setup Inicial
import pandas as pd
import numpy as np
from statsmodels.tsa.seasonal import seasonal_decompose
import warnings
warnings.filterwarnings('ignore')

print("💻 DESCOMPOSICIÓN ESTACIONAL DE VENTAS")
print("="*70)

if USAR_DATOS_REALES:
    # Agregar ventas totales por mes
    monthly = df.groupby('fecha')['ventas'].sum().reset_index().sort_values('fecha')
    monthly = monthly.set_index('fecha')
    
    # Asegurar frecuencia mensual
    monthly = monthly.asfreq('MS')
    monthly['ventas'] = monthly['ventas'].interpolate()
    
    # Descomposición aditiva (período=12 meses)
    print("\n1️⃣ DESCOMPOSICIÓN ADITIVA (período=12):")
    decomposition = seasonal_decompose(monthly['ventas'], model='additive', period=12)
    
    # Tendencia
    trend = decomposition.trend.dropna()
    print(f"   Tendencia: ${trend.iloc[0]:,.2f} → ${trend.iloc[-1]:,.2f}")
    print(f"   Crecimiento: {(trend.iloc[-1]/trend.iloc[0]-1)*100:.2f}% en {len(trend)} meses")
    
    # Estacionalidad (índices por mes)
    seasonal = decomposition.seasonal
    print("\n2️⃣ ÍNDICES ESTACIONALES (por mes):")
    seasonal_monthly = seasonal.groupby(seasonal.index.month).mean()
    for mes, indice in seasonal_monthly.items():
        nombre_mes = ['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic'][mes-1]
        print(f"   {nombre_mes}: {indice:+,.2f}")
    
    # Mes con mayor estacionalidad
    mes_max = seasonal_monthly.idxmax()
    mes_min = seasonal_monthly.idxmin()
    print(f"\n   Pico estacional: mes {mes_max} (+{seasonal_monthly.max():,.2f})")
    print(f"   Valle estacional: mes {mes_min} ({seasonal_monthly.min():,.2f})")
    
    # Residuo
    resid = decomposition.resid.dropna()
    print(f"\n3️⃣ RESIDUO (ruido):")
    print(f"   Promedio: {resid.mean():,.2f}")
    print(f"   Desviación: {resid.std():,.2f}")
    print(f"   Mínimo: {resid.min():,.2f}")
    print(f"   Máximo: {resid.max():,.2f}")
    
    # Ventas ajustadas estacionalmente
    print("\n4️⃣ VENTAS AJUSTADAS ESTACIONALMENTE:")
    ventas_ajustadas = monthly['ventas'] - seasonal
    print(f"   Últimos 6 meses (ajustados):")
    for fecha, valor in ventas_ajustadas.tail(6).items():
        print(f"   {fecha.strftime('%Y-%m')}: ${valor:,.2f} (original: ${monthly.loc[fecha, 'ventas']:,.2f})")
    
    print(f"\n✅ Descomposición completada")
else:
    print("⚠️  No hay datos reales disponibles")

print("\n" + "="*70)

# COMMAND ----------

# DBTITLE 1,🔍 Teoría: Descomposición avanzada con datos reales
# MAGIC %md
# MAGIC ## 🔍 Descomposición avanzada con datos reales de Los Andes Market
# MAGIC
# MAGIC ### 📊 Profundizando el análisis estacional
# MAGIC
# MAGIC El Setup Inicial ya cubrió descomposición aditiva básica. Ahora profundizamos con:
# MAGIC
# MAGIC 1. **Modelo multiplicativo:** La estacionalidad crece con la tendencia
# MAGIC ```python
# MAGIC result = seasonal_decompose(monthly['ventas'], model='multiplicative', period=12)
# MAGIC # Útil cuando los picos estacionales son mayores en años con más ventas
# MAGIC ```
# MAGIC
# MAGIC 2. **Descomposición por sucursal:** Cada sucursal tiene su propio patrón
# MAGIC ```python
# MAGIC for sucursal in df['sucursal_nombre'].unique():
# MAGIC     datos = df[df['sucursal_nombre'] == sucursal]
# MAGIC     result = seasonal_decompose(datos['ventas'], period=12)
# MAGIC ```
# MAGIC
# MAGIC 3. **Comparación aditivo vs multiplicativo:**
# MAGIC * Aditivo: estacionalidad constante ($10K arriba/bajo del promedio)
# MAGIC * Multiplicativo: estacionalidad proporcional (10% arriba/bajo del promedio)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 💡 Preguntas de negocio
# MAGIC * ¿Qué meses son consistentemente altos/bajos en todas las sucursales?
# MAGIC * ¿La estacionalidad es constante (aditivo) o proporcional (multiplicativo)?
# MAGIC * ¿Qué sucursal tiene la mayor estacionalidad (más volátil)?
# MAGIC * ¿Hay sucursales sin estacionalidad (ventas planas todo el año)?

# COMMAND ----------

# DBTITLE 1,Práctica: Aditivo vs multiplicativo y sucursales
import pandas as pd
import numpy as np
from statsmodels.tsa.seasonal import seasonal_decompose

print("🔍 DESCOMPOSICIÓN AVANZADA CON DATOS REALES DE LOS ANDES MARKET")
print("="*70)

if USAR_DATOS_REALES:
    # Serie agregada
    monthly = df.groupby('fecha')['ventas'].sum().sort_index()
    monthly = monthly.asfreq('MS').interpolate()

    print("\n1️⃣  COMPARACIÓN: ADITIVO VS MULTIPLICATIVO")
    print("-"*70)

    # Aditivo
    decomp_adit = seasonal_decompose(monthly, model='additive', period=12)
    # Multiplicativo
    decomp_mult = seasonal_decompose(monthly, model='multiplicative', period=12)

    print("\n   Tendencia (aditivo):")
    trend_adit = decomp_adit.trend.dropna()
    print(f"      Inicio: ${trend_adit.iloc[0]:,.0f} → Fin: ${trend_adit.iloc[-1]:,.0f}")
    print(f"      Crecimiento: {(trend_adit.iloc[-1]/trend_adit.iloc[0]-1)*100:.1f}%")

    print("\n   Tendencia (multiplicativo):")
    trend_mult = decomp_mult.trend.dropna()
    print(f"      Inicio: ${trend_mult.iloc[0]:,.0f} → Fin: ${trend_mult.iloc[-1]:,.0f}")
    print(f"      Crecimiento: {(trend_mult.iloc[-1]/trend_mult.iloc[0]-1)*100:.1f}%")

    print("\n   Índices estacionales (comparación):")
    nombres_mes = ['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic']
    seasonal_adit = decomp_adit.seasonal.groupby(decomp_adit.seasonal.index.month).mean()
    seasonal_mult = decomp_mult.seasonal.groupby(decomp_mult.seasonal.index.month).mean()

    for mes in range(1, 13):
        print(f"      {nombres_mes[mes-1]}: aditivo {seasonal_adit[mes]:+,.0f} | multiplicativo {seasonal_mult[mes]:.3f}")

    print("\n   💡 Aditivo: desviación en $ | Multiplicativo: factor (1.0 = promedio)")

    print("\n" + "="*70)
    print("\n2️⃣  DESCOMPOSICIÓN POR SUCURSAL (top 5)")
    print("-"*70)

    sucursales = df['sucursal_nombre'].unique()[:5]
    resultados_sucursal = []

    for suc in sucursales:
        datos = df[df['sucursal_nombre'] == suc].groupby('fecha')['ventas'].sum().sort_index()
        datos = datos.asfreq('MS').interpolate()
        if len(datos) >= 24:
            result = seasonal_decompose(datos, model='additive', period=12)
            seasonal_vals = result.seasonal.groupby(result.seasonal.index.month).mean()
            amplitud = seasonal_vals.max() - seasonal_vals.min()
            resultados_sucursal.append({
                'sucursal': suc,
                'amplitud_estacional': amplitud,
                'mes_pico': nombres_mes[int(seasonal_vals.idxmax())-1],
                'mes_valle': nombres_mes[int(seasonal_vals.idxmin())-1],
                'tendencia': (result.trend.dropna().iloc[-1] / result.trend.dropna().iloc[0] - 1) * 100
            })

    if resultados_sucursal:
        df_sucursal_decomp = pd.DataFrame(resultados_sucursal).sort_values('amplitud_estacional', ascending=False)
        print("\n   Estacionalidad por sucursal:")
        print(df_sucursal_decomp.round(2))
        print("\n   💡 Amplitud alta = estacionalidad marcada (ventas varían mucho por mes)")
else:
    print("⚠️  No hay datos reales disponibles")

print("\n" + "="*70)

# COMMAND ----------

# DBTITLE 1,Ajuste y anomalías (contexto)
# MAGIC %md
# MAGIC ### Ajuste estacional y detección de anomalías
# MAGIC
# MAGIC Restar el componente estacional produce las **ventas ajustadas** (la tendencia limpia, comparable mes a mes). Y los residuos que quedan más allá de ±2σ señalan **meses anómalos**: promociones, crisis o eventos inusuales que la estacionalidad no explica.

# COMMAND ----------

# DBTITLE 1,Práctica: Ajuste estacional y anomalías
import pandas as pd
import numpy as np
from statsmodels.tsa.seasonal import seasonal_decompose

print("🔍 AJUSTE ESTACIONAL Y DETECCIÓN DE ANOMALÍAS")
print("="*70)

if USAR_DATOS_REALES:
    # Serie agregada y descomposición aditiva
    monthly = df.groupby('fecha')['ventas'].sum().sort_index()
    monthly = monthly.asfreq('MS').interpolate()
    decomp_adit = seasonal_decompose(monthly, model='additive', period=12)

    print("\n3️⃣  AJUSTE ESTACIONAL: Ventas sin estacionalidad")
    print("-"*70)

    ventas_ajustadas = monthly - decomp_adit.seasonal
    print("\n   Ventas originales vs ajustadas (últimos 12 meses):")
    comparacion = pd.DataFrame({
        'ventas_originales': monthly.tail(12).round(0),
        'ventas_ajustadas': ventas_ajustadas.tail(12).round(0)
    })
    comparacion['diferencia'] = (comparacion['ventas_originales'] - comparacion['ventas_ajustadas']).round(0)
    print(comparacion)
    print("\n   💡 Ventas ajustadas eliminan el patrón estacional → tendencia limpia")

    print("\n" + "="*70)
    print("\n4️⃣  DETECCIÓN DE ANOMALÍAS (residuos)")
    print("-"*70)

    resid = decomp_adit.resid.dropna()
    umbral = 2 * resid.std()
    anomalias = resid[np.abs(resid) > umbral]

    print(f"\n   Residuo: media={resid.mean():,.0f}, std={resid.std():,.0f}")
    print(f"   Umbral anomalía: ±${umbral:,.0f}")
    print(f"   Anomalías detectadas: {len(anomalias)} de {len(resid)}")
    if len(anomalias) > 0:
        print("\n   Meses anómalos:")
        for fecha, valor in anomalias.items():
            print(f"      {fecha.strftime('%Y-%m')}: residuo {valor:+,.0f}")
    print("\n   💡 Residuos > 2σ indican eventos inusuales (promociones, crisis, etc.)")
else:
    print("⚠️  No hay datos reales disponibles")

print("\n" + "="*70)

# COMMAND ----------

# DBTITLE 1,🎓 Conclusiones
# MAGIC %md
# MAGIC ## 🎓 Conclusiones
# MAGIC
# MAGIC ### ✅ Lo que aprendiste
# MAGIC
# MAGIC 1. **Descomposición de series** (seasonal_decompose: tendencia, estacionalidad, residuo)
# MAGIC 2. **Modelo aditivo vs multiplicativo** (según la estacionalidad crezca o no con la tendencia)
# MAGIC 3. **Índices estacionales** (factor por mes: >1 sobre el promedio, <1 bajo el promedio)
# MAGIC 4. **Ajuste estacional** (eliminar el efecto estacional para ver la tendencia real)
# MAGIC 5. **Detección de anomalías** (residuos fuera de ±2σ para investigar)
# MAGIC 6. **Caso integrador** (descomposición completa de ventas reales)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎉 ¡Felicitaciones! Completaste el módulo 07
# MAGIC
# MAGIC Ya dominas:
# MAGIC
# MAGIC ✅ Manipular series con DatetimeIndex y resample.   
# MAGIC ✅ Calcular ventanas móviles y suavizar series.   
# MAGIC ✅ Deflactar con IPC y calcular CAGR real.   
# MAGIC ✅ Generar pronósticos y evaluarlos con MAE, MAPE y RMSE.   
# MAGIC ✅ Descomponer series y detectar anomalías en residuos.   
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 💪 Reto final del módulo 07
# MAGIC
# MAGIC **Proyecto integrador:**
# MAGIC
# MAGIC ✅ Toma la serie de ventas mensuales de Los Andes Market (2019-2023).   
# MAGIC ✅ Resamplea, suaviza y calcula el CAGR real deflactando por IPC.   
# MAGIC ✅ Pronostica el próximo año con naive seasonal y mide el MAPE.   
# MAGIC ✅ Descompón la serie y ajusta por estacionalidad antes de presentar.   
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC
# MAGIC <div style="background: linear-gradient(90deg, #2563eb 0%, #60a5fa 100%); padding: 20px; border-radius: 10px; color: white; text-align: center;">
# MAGIC   <h3>📈 ¡Módulo 07 Completado!</h3>
# MAGIC </div>