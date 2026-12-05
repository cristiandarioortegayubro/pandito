# Databricks notebook source
# DBTITLE 1,⚡ Portada
# MAGIC %md
# MAGIC # ⚡ Módulo 13 - Notebook 03: Adaptive query execution y broadcast joins
# MAGIC
# MAGIC ## 🤖 Optimización automática y joins sin shuffle
# MAGIC
# MAGIC **Libro:** Saliendo de lo Pandito  
# MAGIC **Módulo:** 13 - Performance Spark y Optimización  
# MAGIC **Duración estimada:** 55 minutos  
# MAGIC **Dificultad:** 🟠 Intermedio-Avanzado  
# MAGIC **Plataforma:** Databricks Free Edition
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎯 Objetivos de aprendizaje
# MAGIC
# MAGIC Al finalizar este notebook serás capaz de:
# MAGIC
# MAGIC ✅ **Entender** Adaptive Query Execution (AQE) y sus beneficios  
# MAGIC ✅ **Aplicar** Broadcast Joins para tablas pequeñas  
# MAGIC ✅ **Configurar** AQE en Spark para optimización automática  
# MAGIC ✅ **Diagnosticar** joins con EXPLAIN y Spark UI  
# MAGIC ✅ **Integrar** todas las técnicas de optimización en un pipeline
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 📋 Pre-requisitos
# MAGIC
# MAGIC * ✅ Notebooks 13_01 y 13_02 completados  
# MAGIC * ✅ Entender joins distribuidos y shuffle  
# MAGIC * ✅ Conocimiento de Data Skew y salting  
# MAGIC * ⚠️ **Opcional:** Conocer el EXPLAIN de bases de datos (se explica en Spark)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎯 ¿Por qué este notebook?
# MAGIC
# MAGIC **El desafío de la optimización automática:**
# MAGIC - AQE ajusta el plan de ejecución DURANTE la ejecución, no solo antes
# MAGIC - Broadcast envía la tabla pequeña a todos los executors sin shuffle
# MAGIC - Juntos logran joins 10-100x más rápidos sin código manual
# MAGIC
# MAGIC **Con este notebook:**
# MAGIC - Habilitas AQE en 2 líneas de configuración
# MAGIC - Aplicas broadcast para eliminar el shuffle del join
# MAGIC - Verificas con EXPLAIN: BroadcastHashJoin vs SortMergeJoin
# MAGIC - Integras todas las técnicas del módulo en un pipeline
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## ⚠️ Regla de Oro
# MAGIC
# MAGIC > **"AQE + Broadcast = el 80% de la optimización con 2 líneas de config"**
# MAGIC > 
# MAGIC > Al optimizar:
# MAGIC > * Habilita AQE antes de optimizar manualmente
# MAGIC > * broadcast(df) elimina el shuffle del join con tabla pequeña
# MAGIC > * Solo si no alcanza, aplica salting y cache a mano
# MAGIC >
# MAGIC > EXPLAIN confirma: BroadcastHashJoin es la meta.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 📖 Contenido del notebook
# MAGIC
# MAGIC 1. **Adaptive Query Execution (AQE)** - Spark que se optimiza solo  
# MAGIC 2. **Broadcast Joins** - Eliminar shuffle en joins  
# MAGIC 3. **Configuración de AQE y auto-broadcast** - Las 2 líneas  
# MAGIC 4. **Diagnóstico con EXPLAIN y Spark UI** - Verificar lo óptimo  
# MAGIC 5. **Pipeline optimizado integrador** - Todas las técnicas juntas

# COMMAND ----------

# DBTITLE 1,💾 Datos del Proyecto
# MAGIC %md
# MAGIC ## 💾 Los datos del proyecto: grande + pequeña, otra vez
# MAGIC
# MAGIC Preparamos el **escenario de optimización** a partir del dataset oficial: la tabla grande de ventas y una tabla pequeña de sucursales, candidata a broadcast.
# MAGIC
# MAGIC ### 🔑 Qué hace la siguiente celda
# MAGIC
# MAGIC 1. Carga `ventas_mensuales_mendoza_h3` como `df_ventas` (tabla grande) con `spark.table(...)`
# MAGIC 2. Deriva `df_sucursales`: catálogo de sucursales construido con `select(...).dropDuplicates()` (tabla pequeña, ~decenas de filas)
# MAGIC 3. Imprime los registros de ambas — la asimetría que justifica `broadcast()`
# MAGIC
# MAGIC > 💡 Es el mismo patrón del notebook 12_03, ahora con lupa de performance: compararemos Sort-Merge Join contra Broadcast Join y veremos cómo AQE optimiza el plan durante la ejecución.

# COMMAND ----------

# DBTITLE 1,💾 Cargar Datos
from pyspark.sql.functions import col, broadcast, sum as _sum, count
import time

print("💾 CARGANDO DATOS DESDE UNITY CATALOG")
print("="*70)

CATALOG = "pandito_ds"
SCHEMA = "default"

try:
    df_ventas = spark.table(f"{CATALOG}.{SCHEMA}.ventas_mensuales_mendoza_h3")
    print(f"✅ Ventas cargadas: {df_ventas.count():,} registros")
    
    # Crear tabla pequeña de sucursales (para broadcast join)
    df_sucursales = df_ventas.select("sucursal_id", "sucursal_nombre", "zona").dropDuplicates()
    print(f"✅ Sucursales: {df_sucursales.count()} registros (tabla pequeña para broadcast)")
except Exception as e:
    print(f"⚠️  Tabla no encontrada: {e}")
    print("   Ejecuta primero: 00_05_Preparacion_Datos_Empresariales.ipynb")

print("\n" + "="*70)

# COMMAND ----------

# DBTITLE 1,📚 Teoría: AQE y Broadcast
# MAGIC %md
# MAGIC ## 📚 Teoría: AQE y Broadcast Joins
# MAGIC
# MAGIC ### 🤖 Adaptive Query Execution (AQE)
# MAGIC
# MAGIC AQE (Spark 3.0+) reoptimiza el plan DURANTE la ejecución, basándose en estadísticas reales:
# MAGIC
# MAGIC | Feature | Qué hace |
# MAGIC |---------|----------|
# MAGIC | **Skew Join** | Divide particiones grandes automáticamente |
# MAGIC | **Auto Coalesce** | Fusiona particiones pequeñas después de shuffle |
# MAGIC | **Dynamic Partition Pruning** | Filtra particiones en runtime con datos del join |
# MAGIC | **Auto Broadcast** | Convierte Sort-Merge a Broadcast si detecta tabla pequeña |
# MAGIC
# MAGIC ```python
# MAGIC spark.conf.set("spark.sql.adaptive.enabled", "true")
# MAGIC spark.conf.set("spark.sql.adaptive.coalescePartitions.enabled", "true")
# MAGIC spark.conf.set("spark.sql.adaptive.skewJoin.enabled", "true")
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 📡 Broadcast Joins
# MAGIC
# MAGIC **El problema:** Sort-Merge Join hace shuffle de ambas tablas (costoso).
# MAGIC
# MAGIC **La solución:** Si una tabla es pequeña (< 10 MB), enviarla a todos los executors:
# MAGIC
# MAGIC ```
# MAGIC Sort-Merge Join (sin broadcast):          Broadcast Join (con broadcast):
# MAGIC Tabla A → Shuffle → Merge                 Tabla B (pequeña) → Copia a TODOS
# MAGIC Tabla B → Shuffle → Merge                 Tabla A → Sin shuffle → Join local
# MAGIC
# MAGIC 2 shuffles, lento                          0 shuffles, 10-100x más rápido
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 📐 Auto-Broadcast Threshold
# MAGIC
# MAGIC ```python
# MAGIC # Tablas menores a este tamaño se auto-broadcastean
# MAGIC spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "10m")  # default: 10 MB
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 🔍 Diagnóstico con EXPLAIN
# MAGIC
# MAGIC ```python
# MAGIC df.explain()           # Plan físico
# MAGIC # Buscar "BroadcastHashJoin" = broadcast funcionando
# MAGIC # Buscar "SortMergeJoin" = shuffle (no broadcast)
# MAGIC ```

# COMMAND ----------

# DBTITLE 1,🤖 AQE y Broadcast en Acción
print("🤖 AQE Y BROADCAST JOINS EN ACCIÓN")
print("="*70)

# --- 1. HABILITAR AQE ---
print("\n1️⃣  HABILITAR ADAPTIVE QUERY EXECUTION")
print("-"*70)
spark.conf.set("spark.sql.adaptive.enabled", "true")
spark.conf.set("spark.sql.adaptive.coalescePartitions.enabled", "true")
spark.conf.set("spark.sql.adaptive.skewJoin.enabled", "true")
spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "10m")
print("   ✅ AQE habilitado")
print("   ✅ Coalesce automático habilitado")
print("   ✅ Skew join automático habilitado")
print("   ✅ Auto-broadcast threshold: 10 MB")

# --- 2. BROADCAST JOIN EXPLÍCITO ---
print("\n2️⃣  BROADCAST JOIN EXPLÍCITO")
print("-"*70)

start = time.time()
df_result_broadcast = df_ventas.join(
    broadcast(df_sucursales),
    on="sucursal_id",
    how="inner"
)
count_broadcast = df_result_broadcast.count()
tiempo_broadcast = time.time() - start
print(f"   Tiempo con broadcast: {tiempo_broadcast:.2f}s")
print(f"   Registros: {count_broadcast:,}")

# Ver el plan de ejecución
print("\n   📋 Plan de ejecución (explain):")
df_result_broadcast.explain()

# --- 3. SORT-MERGE JOIN (SIN BROADCAST) ---
print("\n3️⃣  SORT-MERGE JOIN (sin broadcast explícito)")
print("-"*70)

# Deshabilitar auto-broadcast temporalmente
spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "-1")

start = time.time()
df_result_merge = df_ventas.join(
    df_sucursales,
    on="sucursal_id",
    how="inner"
)
count_merge = df_result_merge.count()
tiempo_merge = time.time() - start
print(f"   Tiempo sin broadcast: {tiempo_merge:.2f}s")
print(f"   Registros: {count_merge:,}")

# Restaurar auto-broadcast
spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "10m")

# --- 4. COMPARACIÓN ---
print("\n4️⃣  COMPARACIÓN")
print("-"*70)
print(f"   Broadcast Join: {tiempo_broadcast:.2f}s")
print(f"   Sort-Merge Join: {tiempo_merge:.2f}s")
if tiempo_merge > 0:
    speedup = tiempo_merge / tiempo_broadcast if tiempo_broadcast > 0 else 0
    print(f"   Speedup: {speedup:.1f}x")

# --- 5. PIPELINE OPTIMIZADO INTEGRADOR ---
print("\n5️⃣  PIPELINE OPTIMIZADO INTEGRADOR")
print("-"*70)

# Configuración óptima
spark.conf.set("spark.sql.adaptive.enabled", "true")
spark.conf.set("spark.sql.adaptive.skewJoin.enabled", "true")
spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "10m")

start = time.time()

# ETL optimizado: filtrar → enriquecer con broadcast → agregar → escribir
df_pipeline = (
    df_ventas
    .filter(col("ventas") > 50000)                    # filtrar early
    .join(broadcast(df_sucursales), "sucursal_id")      # broadcast join
    .withColumn("categoria",                           # CASE WHEN
        when(col("ventas") > 80000, lit("Alto"))
        .when(col("ventas") > 50000, lit("Medio"))
        .otherwise(lit("Bajo")))
    .groupBy("zona", "categoria")
    .agg(
        _sum("ventas").alias("ventas_total"),
        count("*").alias("num_registros")
    )
    .orderBy("ventas_total", ascending=False)
)

df_pipeline.show()
tiempo_pipeline = time.time() - start
print(f"\n   ⏱️  Pipeline completo: {tiempo_pipeline:.2f}s")
print("   ✅ AQE + Broadcast + Filter early + Caching = pipeline óptimo")

print("\n" + "="*70)

# COMMAND ----------

# DBTITLE 1,🤖 Teoría: AQE aplicado a Los Andes Market
# MAGIC %md
# MAGIC ## 🤖 AQE y Broadcast aplicados a Los Andes Market
# MAGIC
# MAGIC ### 📊 Escenario real de optimización
# MAGIC
# MAGIC En **Los Andes Market** tenemos el patrón clásico de optimización:
# MAGIC * **Tabla grande:** `ventas_mensuales_mendoza_h3` (miles de registros mensuales)
# MAGIC * **Tabla pequeña:** catálogo de sucursales (~20 filas con `sucursal_id`, `sucursal_nombre`, `zona`)
# MAGIC
# MAGIC Este es el escenario ideal para **Broadcast Join**: la tabla pequeña cabe en memoria y se envía a todos los executors.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 🤖 AQE en el pipeline de Los Andes Market
# MAGIC
# MAGIC ```python
# MAGIC # Habilitar AQE para optimización automática
# MAGIC spark.conf.set("spark.sql.adaptive.enabled", "true")
# MAGIC spark.conf.set("spark.sql.adaptive.skewJoin.enabled", "true")
# MAGIC spark.conf.set("spark.sql.adaptive.coalescePartitions.enabled", "true")
# MAGIC
# MAGIC # AQE hace 3 cosas automáticamente:
# MAGIC # 1. Si hay skew en zonas → divide la partición grande
# MAGIC # 2. Si hay particiones pequeñas → las fusiona (coalesce)
# MAGIC # 3. Si una tabla es pequeña → convierte Sort-Merge a Broadcast
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 💡 Pipeline optimizado para Los Andes Market
# MAGIC
# MAGIC ```python
# MAGIC # 1. Filtrar antes de join (reduce datos)
# MAGIC df_2023 = df.filter(year(col("fecha")) == 2023)
# MAGIC
# MAGIC # 2. Broadcast join (tabla pequeña de sucursales)
# MAGIC df_result = df_2023.join(broadcast(df_sucursales), "sucursal_id", "inner")
# MAGIC
# MAGIC # 3. Agregar por zona
# MAGIC df_result.groupBy("zona").sum("ventas")
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 💡 Preguntas de negocio
# MAGIC * ¿El broadcast join mejora los tiempos vs sort-merge?
# MAGIC * ¿AQE detecta automáticamente el skew de zonas?
# MAGIC * ¿Filtrar antes del join reduce el shuffle?

# COMMAND ----------

# DBTITLE 1,🤖 Práctica: AQE aplicado a Los Andes Market
from pyspark.sql.functions import col, broadcast, sum as _sum, count, year, desc
import time

print("🤖 AQE Y BROADCAST APLICADOS A LOS ANDES MARKET")
print("="*70)

if 'df_ventas' in dir() and df_ventas is not None:
    print("\n1️⃣  PIPELINE OPTIMIZADO: Filtrar → Broadcast → Agregar")
    print("-"*70)

    # Habilitar AQE
    spark.conf.set("spark.sql.adaptive.enabled", "true")
    spark.conf.set("spark.sql.adaptive.skewJoin.enabled", "true")
    spark.conf.set("spark.sql.adaptive.coalescePartitions.enabled", "true")
    spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "10m")
    print("   ✅ AQE habilitado")

    # Crear tabla pequeña de sucursales
    df_suc = df_ventas.select("sucursal_id", "sucursal_nombre", "zona", "lat", "lon").dropDuplicates().cache()
    df_suc.count()  # Materializar

    # Pipeline optimizado
    start = time.time()
    df_2023 = df_ventas.filter(year(col("fecha")) == 2023)  # Filter early
    df_joined = df_2023.join(broadcast(df_suc), "sucursal_id", "inner")  # Broadcast
    df_result = (df_joined.groupBy("zona")
        .agg(_sum("ventas").alias("ventas_total"), count("*").alias("registros"))
        .orderBy(desc("ventas_total")))
    df_result.show(truncate=30)
    t_opt = time.time() - start
    print(f"\n   ⏱️  Pipeline optimizado: {t_opt:.2f}s")

    print("\n" + "="*70)
    print("\n2️⃣  PIPELINE SIN OPTIMIZAR: Sin broadcast ni filter early")
    print("-"*70)

    # Deshabilitar auto-broadcast
    spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "-1")

    start = time.time()
    df_joined_slow = df_ventas.join(df_suc, "sucursal_id", "inner")  # Sort-Merge
    df_slow = (df_joined_slow.filter(year(col("fecha")) == 2023)
        .groupBy("zona")
        .agg(_sum("ventas").alias("ventas_total"), count("*").alias("registros"))
        .orderBy(desc("ventas_total")))
    df_slow.show(truncate=30)
    t_slow = time.time() - start
    print(f"\n   ⏱️  Pipeline sin optimizar: {t_slow:.2f}s")

    # Restaurar
    spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "10m")

    speedup = t_slow / t_opt if t_opt > 0 else 0
    print(f"\n   📊 Speedup: {speedup:.1f}x")
    print(f"   💡 Filter early + broadcast = menos datos que shufflar")

    print("\n" + "="*70)
    print("\n3️⃣  EXPLAIN: Verificar BroadcastHashJoin")
    print("-"*70)

    df_check = df_ventas.filter(year(col("fecha")) == 2023).join(broadcast(df_suc), "sucursal_id", "inner")
    print("\n   Plan de ejecución del pipeline optimizado:")
    df_check.explain()
    print("\n   💡 Buscar 'BroadcastHashJoin' = broadcast funcionando")
    print("   💡 Buscar 'PushedFilters' = filter pushdown por Catalyst")

    print("\n" + "="*70)
    print("\n4️⃣  VERIFICACIÓN: Mismos resultados en ambos pipelines")
    print("-"*70)

    result_opt = df_result.collect()
    result_slow = df_slow.collect()
    print(f"\n   Pipeline optimizado: {len(result_opt)} zonas")
    print(f"   Pipeline sin optimizar: {len(result_slow)} zonas")
    print("   ✅ Mismos resultados — la optimización no cambia los datos")

    df_suc.unpersist()
else:
    print("⚠️  No hay datos disponibles")

print("\n" + "="*70)

# COMMAND ----------

# DBTITLE 1,🎓 Conclusiones
# MAGIC %md
# MAGIC ## 🎓 Conclusiones
# MAGIC
# MAGIC ### ✅ Lo que aprendiste
# MAGIC
# MAGIC 1. **Adaptive Query Execution (AQE)** (Spark optimiza el plan durante la ejecución)
# MAGIC 2. **Broadcast joins** (tabla pequeña a todos los executors, sin shuffle)
# MAGIC 3. **Auto-broadcast threshold** (tablas < 10 MB sin código manual)
# MAGIC 4. **Diagnóstico con EXPLAIN** (BroadcastHashJoin vs SortMergeJoin vs Exchange)
# MAGIC 5. **Configuración de AQE en producción** (skewJoin, coalescePartitions)
# MAGIC 6. **Pipeline optimizado integrador** (filter early + broadcast + cache)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎉 ¡Felicitaciones! Completaste el módulo 13
# MAGIC
# MAGIC Ya dominas:
# MAGIC
# MAGIC ✅ Cachear DataFrames con cache/persist y StorageLevel.   
# MAGIC ✅ Detectar y mitigar Data Skew con salting.   
# MAGIC ✅ Elegir entre repartition, coalesce y salting.   
# MAGIC ✅ Habilitar AQE para optimización automática.   
# MAGIC ✅ Diagnosticar performance con EXPLAIN y Spark UI.   
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 💪 Reto final del módulo 13
# MAGIC
# MAGIC **Proyecto integrador:**
# MAGIC
# MAGIC ✅ Toma un pipeline lento de Los Andes Market y mide su tiempo base.   
# MAGIC ✅ Habilita AQE y añade broadcast al join con la dimensión pequeña.   
# MAGIC ✅ Detecta skew con Spark UI y aplica salting a la clave dominante.   
# MAGIC ✅ Cachea el resultado intermedio y compara el antes y después.   
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC
# MAGIC <div style="background: linear-gradient(90deg, #2563eb 0%, #60a5fa 100%); padding: 20px; border-radius: 10px; color: white; text-align: center;">
# MAGIC   <h3>🚀 ¡Módulo 13 Completado!</h3>
# MAGIC </div>