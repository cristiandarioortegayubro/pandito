# Databricks notebook source
# DBTITLE 1,⚡ Portada
# MAGIC %md
# MAGIC # 🏗️ Módulo 14 - Notebook 04: Vistas, Unity Catalog y permisos
# MAGIC
# MAGIC ## 🔒 Gobernanza de Datos en Databricks
# MAGIC
# MAGIC **Libro:** Saliendo de lo Pandito  
# MAGIC **Módulo:** 14 - SQL Editor y Databricks SQL  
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
# MAGIC ✅ **Crear** vistas SQL (CREATE VIEW)  
# MAGIC ✅ **Entender** la arquitectura de Unity Catalog  
# MAGIC ✅ **Navegar** catálogos, schemas y tablas  
# MAGIC ✅ **Aplicar** CREATE TABLE AS SELECT (CTAS)  
# MAGIC ✅ **Configurar** permisos básicos con GRANT/REVOKE  
# MAGIC ✅ **Implementar** gobernanza de datos
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 📋 Pre-requisitos
# MAGIC
# MAGIC * ✅ Notebooks 14_01 al 14_03 completados  
# MAGIC * ✅ Conocimiento de JOINs y CTEs  
# MAGIC * ⚠️ **Opcional:** Conocer permisos de bases de datos (se explica GRANT/REVOKE)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎯 ¿Por qué este notebook?
# MAGIC
# MAGIC **El desafío de la gobernanza:**
# MAGIC - Los análisis crecen y otros equipos quieren acceder
# MAGIC - Las vistas reutilizan SQL sin duplicar tablas
# MAGIC - Unity Catalog organiza todo: catálogo → schema → tabla
# MAGIC - GRANT/REVOKE controla quién ve qué
# MAGIC
# MAGIC **Con este notebook:**
# MAGIC - Creas vistas reutilizables con CREATE VIEW
# MAGIC - Navegas catálogos, schemas y tablas
# MAGIC - Materializas consultas con CTAS
# MAGIC - Configuras permisos con GRANT y REVOKE
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## ⚠️ Regla de Oro
# MAGIC
# MAGIC > **"Vista para reutilizar, CTAS para materializar, GRANT para compartir"**
# MAGIC > 
# MAGIC > Al gobernar datos:
# MAGIC > * CREATE VIEW guarda la lógica, no los datos
# MAGIC > * CTAS materializa el resultado como tabla física
# MAGIC > * Sin USE SCHEMA, el SELECT falla aunque la tabla esté permitida
# MAGIC >
# MAGIC > La gobernanza no es burocracia: es quién ve qué, por escrito.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 📖 Contenido del notebook
# MAGIC
# MAGIC 1. **CREATE VIEW** - Vistas para reutilizar consultas  
# MAGIC 2. **Unity Catalog** - Arquitectura de gobernanza  
# MAGIC 3. **Catálogos y Schemas** - Organización de datos  
# MAGIC 4. **CREATE TABLE AS SELECT** - Crear tablas desde consultas  
# MAGIC 5. **GRANT/REVOKE** - Permisos y seguridad  
# MAGIC 6. **Caso integrador** - Data layer empresarial

# COMMAND ----------

# DBTITLE 1,💾 Datos del Proyecto
# MAGIC %md
# MAGIC ## 💾 Los datos del proyecto: explorando la jerarquía de Unity Catalog
# MAGIC
# MAGIC Antes de crear vistas y permisos, recorremos con SQL la estructura de gobernanza donde vive el dataset del proyecto.
# MAGIC
# MAGIC ### 🔑 Qué hace la siguiente celda
# MAGIC
# MAGIC 1. Consulta el catálogo activo con `current_catalog()` y lista todos con `SHOW CATALOGS`
# MAGIC 2. Recorre la jerarquía con `SHOW SCHEMAS IN pandito_ds` y `SHOW TABLES IN pandito_ds.default`
# MAGIC 3. Describe la estructura de la tabla principal con `DESCRIBE TABLE`
# MAGIC
# MAGIC > 💡 Catalogo → schema → tabla: esta jerarquía es exactamente la que gobernaremos con `CREATE VIEW`, CTAS y `GRANT/REVOKE` a lo largo del notebook.

# COMMAND ----------

# DBTITLE 1,💾 Cargar Datos Reales
# MAGIC %sql
# MAGIC -- 💾 CARGA: Explorar estructura de Unity Catalog
# MAGIC
# MAGIC -- Ver catálogo actual
# MAGIC SELECT current_catalog();
# MAGIC
# MAGIC -- Listar catálogos disponibles
# MAGIC SHOW CATALOGS;
# MAGIC
# MAGIC -- Listar schemas en el catálogo del proyecto
# MAGIC SHOW SCHEMAS IN pandito_ds;
# MAGIC
# MAGIC -- Listar tablas en el schema default
# MAGIC SHOW TABLES IN pandito_ds.default;
# MAGIC
# MAGIC -- Ver estructura de la tabla principal
# MAGIC DESCRIBE TABLE pandito_ds.default.ventas_mensuales_mendoza_h3;

# COMMAND ----------

# DBTITLE 1,📚 Teoría: Vistas y Unity Catalog
# MAGIC %md
# MAGIC ## 📚 Teoría: Vistas, Unity Catalog y Gobernanza
# MAGIC
# MAGIC ### 🏗️ CREATE VIEW: Vistas SQL
# MAGIC
# MAGIC **Vista:** Una consulta SQL guardada como objeto. Se usa como una tabla virtual.
# MAGIC
# MAGIC ```sql
# MAGIC -- Crear vista de ventas anuales
# MAGIC CREATE OR REPLACE VIEW pandito_ds.default.vw_ventas_anuales AS
# MAGIC SELECT 
# MAGIC   sucursal_id,
# MAGIC   YEAR(fecha) AS anio,
# MAGIC   COUNT(*) AS meses,
# MAGIC   ROUND(SUM(ventas), 2) AS ventas_totales,
# MAGIC   ROUND(AVG(ventas), 2) AS ventas_promedio
# MAGIC FROM pandito_ds.default.ventas_mensuales_mendoza_h3
# MAGIC GROUP BY sucursal_id, YEAR(fecha);
# MAGIC
# MAGIC -- Usar la vista
# MAGIC SELECT * FROM pandito_ds.default.vw_ventas_anuales ORDER BY ventas_totales DESC;
# MAGIC ```
# MAGIC
# MAGIC **Ventajas de las vistas:**
# MAGIC * 🔒 Seguridad: Ocultar columnas sensibles
# MAGIC * ♻️ Reutilización: Una consulta, múltiples usos
# MAGIC * 📦 Abstracción: Simplificar consultas complejas
# MAGIC * 🔄 Actualización automática: Refleja cambios en datos base
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 🗄️ Unity Catalog: Arquitectura
# MAGIC
# MAGIC **Unity Catalog** es el sistema de gobernanza de datos de Databricks:
# MAGIC
# MAGIC ```
# MAGIC Metastore (Cuenta Databricks)
# MAGIC └── Catálogo (pandito_ds)
# MAGIC     └── Schema (default)
# MAGIC         ├── Tabla: ventas_mensuales_mendoza_h3
# MAGIC         ├── Tabla: dl_sequences_lstm
# MAGIC         ├── Vista: vw_ventas_anuales
# MAGIC         └── Volume: archivos/
# MAGIC ```
# MAGIC
# MAGIC **Niveles de gobernanza:**
# MAGIC | Nivel | Qué controla | Ejemplo |
# MAGIC |-------|-------------|---------|
# MAGIC | **Catálogo** | Acceso a bases de datos | `pandito_ds` |
# MAGIC | **Schema** | Agrupación de tablas | `default`, `staging` |
# MAGIC | **Tabla** | Datos individuales | `ventas_mensuales_mendoza_h3` |
# MAGIC | **Columna** | Granularidad fina | `ventas`, `sucursal_id` |
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 📦 CREATE TABLE AS SELECT (CTAS)
# MAGIC
# MAGIC ```sql
# MAGIC -- Crear tabla resumen desde consulta
# MAGIC CREATE TABLE IF NOT EXISTS pandito_ds.default.resumen_sucursales
# MAGIC AS SELECT 
# MAGIC   sucursal_id,
# MAGIC   COUNT(*) AS total_meses,
# MAGIC   ROUND(AVG(ventas), 2) AS promedio_ventas,
# MAGIC   ROUND(MIN(ventas), 2) AS venta_minima,
# MAGIC   ROUND(MAX(ventas), 2) AS venta_maxima
# MAGIC FROM pandito_ds.default.ventas_mensuales_mendoza_h3
# MAGIC GROUP BY sucursal_id;
# MAGIC
# MAGIC -- Consultar la nueva tabla
# MAGIC SELECT * FROM pandito_ds.default.resumen_sucursales
# MAGIC ORDER BY promedio_ventas DESC;
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 🔒 GRANT y REVOKE: Permisos
# MAGIC
# MAGIC ```sql
# MAGIC -- Otorgar permiso de lectura
# MAGIC GRANT SELECT ON TABLE pandito_ds.default.ventas_mensuales_mendoza_h3 TO `user@email.com`;
# MAGIC
# MAGIC -- Otorgar acceso a todo el schema
# MAGIC GRANT USE SCHEMA ON SCHEMA pandito_ds.default TO `user@email.com`;
# MAGIC GRANT SELECT ON ALL TABLES IN SCHEMA pandito_ds.default TO `user@email.com`;
# MAGIC
# MAGIC -- Revocar permiso
# MAGIC REVOKE SELECT ON TABLE pandito_ds.default.ventas_mensuales_mendoza_h3 FROM `user@email.com`;
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 💡 Por qué importa
# MAGIC
# MAGIC **Gobernanza de datos = confianza empresarial:**
# MAGIC * 🔒 **Seguridad:** Control de acceso granular
# MAGIC * 📋 **Auditoría:** Quién accedió a qué datos
# MAGIC * 🏷️ **Linaje:** Trazabilidad de transformaciones
# MAGIC * 🤝 **Colaboración:** Múltiples equipos, mismo datos
# MAGIC * 📊 **Descubrimiento:** Búsqueda y catalogación de datos

# COMMAND ----------

# DBTITLE 1,💻 Setup Inicial
# MAGIC %sql
# MAGIC -- 💻 SETUP: Ejercicios de Vistas y Unity Catalog
# MAGIC
# MAGIC -- Ejercicio 1: Crear vista de KPIs por sucursal
# MAGIC CREATE OR REPLACE VIEW pandito_ds.default.vw_kpis_sucursal AS
# MAGIC SELECT 
# MAGIC   sucursal_id,
# MAGIC   COUNT(*) AS meses_activos,
# MAGIC   ROUND(SUM(ventas), 2) AS ventas_totales,
# MAGIC   ROUND(AVG(ventas), 2) AS ventas_promedio,
# MAGIC   ROUND(MIN(ventas), 2) AS venta_minima,
# MAGIC   ROUND(MAX(ventas), 2) AS venta_maxima,
# MAGIC   ROUND(STDDEV(ventas), 2) AS volatilidad
# MAGIC FROM pandito_ds.default.ventas_mensuales_mendoza_h3
# MAGIC GROUP BY sucursal_id;
# MAGIC
# MAGIC -- Consultar la vista
# MAGIC SELECT * FROM pandito_ds.default.vw_kpis_sucursal ORDER BY ventas_promedio DESC;
# MAGIC
# MAGIC -- Ejercicio 2: Crear tabla resumen anual
# MAGIC CREATE OR REPLACE TABLE pandito_ds.default.resumen_anual_ventas
# MAGIC AS SELECT 
# MAGIC   YEAR(fecha) AS anio,
# MAGIC   sucursal_id,
# MAGIC   ROUND(SUM(ventas), 2) AS ventas_anuales,
# MAGIC   ROUND(AVG(ventas), 2) AS promedio_mensual,
# MAGIC   COUNT(*) AS meses_con_datos
# MAGIC FROM pandito_ds.default.ventas_mensuales_mendoza_h3
# MAGIC GROUP BY YEAR(fecha), sucursal_id;
# MAGIC
# MAGIC -- Verificar la tabla creada
# MAGIC SELECT * FROM pandito_ds.default.resumen_anual_ventas ORDER BY anio DESC, ventas_anuales DESC;
# MAGIC
# MAGIC -- Ejercicio 3: Vista de crecimiento interanual
# MAGIC CREATE OR REPLACE VIEW pandito_ds.default.vw_crecimiento_interanual AS
# MAGIC WITH ventas_anuales AS (
# MAGIC   SELECT sucursal_id, YEAR(fecha) AS anio, SUM(ventas) AS total
# MAGIC   FROM pandito_ds.default.ventas_mensuales_mendoza_h3
# MAGIC   GROUP BY sucursal_id, YEAR(fecha)
# MAGIC )
# MAGIC SELECT 
# MAGIC   sucursal_id,
# MAGIC   anio,
# MAGIC   total,
# MAGIC   LAG(total) OVER (PARTITION BY sucursal_id ORDER BY anio) AS total_anterior,
# MAGIC   ROUND((total - LAG(total) OVER (PARTITION BY sucursal_id ORDER BY anio)) 
# MAGIC     / LAG(total) OVER (PARTITION BY sucursal_id ORDER BY anio) * 100, 2) AS crecimiento_pct
# MAGIC FROM ventas_anuales;
# MAGIC
# MAGIC SELECT * FROM pandito_ds.default.vw_crecimiento_interanual ORDER BY sucursal_id, anio;

# COMMAND ----------

# DBTITLE 1,🏗️ Teoría: Vistas con datos reales
# MAGIC %md
# MAGIC ## 🏗️ Vistas y gobernanza con datos reales de Los Andes Market
# MAGIC
# MAGIC ### 📦 Data layer empresarial
# MAGIC
# MAGIC Con SQL podemos crear **vistas reutilizables** sobre `ventas_mensuales_mendoza_h3` que sirvan como capa de abstracción para diferentes consumidores:
# MAGIC
# MAGIC ```sql
# MAGIC -- Vista para el CFO: resumen anual
# MAGIC CREATE OR REPLACE VIEW vw_ventas_anuales AS
# MAGIC SELECT sucursal_id, YEAR(fecha) AS anio, SUM(ventas) AS total
# MAGIC FROM ventas_mensuales_mendoza_h3
# MAGIC GROUP BY sucursal_id, YEAR(fecha);
# MAGIC
# MAGIC -- Vista para operaciones: KPIs mensuales
# MAGIC CREATE OR REPLACE VIEW vw_kpis_mensuales AS
# MAGIC SELECT sucursal_id, MONTH(fecha) AS mes, AVG(ventas) AS promedio
# MAGIC FROM ventas_mensuales_mendoza_h3
# MAGIC GROUP BY sucursal_id, MONTH(fecha);
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 💡 Preguntas de negocio
# MAGIC * ¿Qué vistas necesitaría el CFO? ¿Y el equipo de operaciones?
# MAGIC * ¿Cómo crear una tabla resumen física con CTAS?
# MAGIC * ¿Qué permisos dar a un analista externo?

# COMMAND ----------

# DBTITLE 1,🏗️ Práctica: Vistas con datos reales
# MAGIC %sql
# MAGIC -- 🏗️ PRÁCTICA: VISTAS Y CTAS CON LOS ANDES MARKET
# MAGIC
# MAGIC -- 1️⃣  VISTA: Dashboard ejecutivo por sucursal
# MAGIC CREATE OR REPLACE VIEW pandito_ds.default.vw_dashboard_sucursal AS
# MAGIC SELECT 
# MAGIC   sucursal_id,
# MAGIC   sucursal_nombre,
# MAGIC   zona,
# MAGIC   COUNT(*) AS meses_activos,
# MAGIC   ROUND(SUM(ventas), 0) AS ventas_totales,
# MAGIC   ROUND(AVG(ventas), 0) AS ventas_promedio,
# MAGIC   ROUND(MAX(ventas), 0) AS mejor_mes,
# MAGIC   ROUND(MIN(ventas), 0) AS peor_mes,
# MAGIC   ROUND(STDDEV(ventas), 0) AS volatilidad,
# MAGIC   CASE 
# MAGIC     WHEN AVG(ventas) > 100000 THEN 'Alto'
# MAGIC     WHEN AVG(ventas) > 50000 THEN 'Medio'
# MAGIC     ELSE 'Bajo'
# MAGIC   END AS rendimiento
# MAGIC FROM pandito_ds.default.ventas_mensuales_mendoza_h3
# MAGIC GROUP BY sucursal_id, sucursal_nombre, zona;
# MAGIC
# MAGIC SELECT * FROM pandito_ds.default.vw_dashboard_sucursal
# MAGIC ORDER BY ventas_promedio DESC;
# MAGIC
# MAGIC -- 2️⃣  VISTA: Evolución mensual con lag
# MAGIC CREATE OR REPLACE VIEW pandito_ds.default.vw_evolucion_mensual AS
# MAGIC SELECT 
# MAGIC   sucursal_nombre,
# MAGIC   zona,
# MAGIC   fecha,
# MAGIC   ROUND(ventas, 0) AS ventas,
# MAGIC   ROUND(LAG(ventas) OVER (PARTITION BY sucursal_id ORDER BY fecha), 0) AS ventas_mes_anterior,
# MAGIC   ROUND(
# MAGIC     (ventas - LAG(ventas) OVER (PARTITION BY sucursal_id ORDER BY fecha)) 
# MAGIC     / LAG(ventas) OVER (PARTITION BY sucursal_id ORDER BY fecha) * 100, 1
# MAGIC   ) AS variacion_pct
# MAGIC FROM pandito_ds.default.ventas_mensuales_mendoza_h3;
# MAGIC
# MAGIC SELECT * FROM pandito_ds.default.vw_evolucion_mensual
# MAGIC ORDER BY ABS(variacion_pct) DESC NULLS LAST
# MAGIC LIMIT 15;
# MAGIC
# MAGIC -- 3️⃣  CTAS: Tabla física resumen anual por zona
# MAGIC CREATE OR REPLACE TABLE pandito_ds.default.resumen_anual_zona AS
# MAGIC SELECT 
# MAGIC   YEAR(fecha) AS anio,
# MAGIC   zona,
# MAGIC   COUNT(DISTINCT sucursal_id) AS sucursales,
# MAGIC   ROUND(SUM(ventas), 0) AS ventas_anuales,
# MAGIC   ROUND(AVG(ventas), 0) AS promedio_mensual,
# MAGIC   ROUND(MAX(ventas), 0) AS mejor_mes,
# MAGIC   ROUND(MIN(ventas), 0) AS peor_mes
# MAGIC FROM pandito_ds.default.ventas_mensuales_mendoza_h3
# MAGIC GROUP BY YEAR(fecha), zona;
# MAGIC
# MAGIC SELECT * FROM pandito_ds.default.resumen_anual_zona
# MAGIC ORDER BY anio DESC, ventas_anuales DESC;
# MAGIC
# MAGIC -- 4️⃣  CTAS: Tabla de outliers (z-score > 1.5)
# MAGIC CREATE OR REPLACE TABLE pandito_ds.default.outliers_ventas AS
# MAGIC SELECT 
# MAGIC   sucursal_nombre,
# MAGIC   zona,
# MAGIC   fecha,
# MAGIC   ROUND(ventas, 0) AS ventas,
# MAGIC   ROUND(promedio, 0) AS promedio_sucursal,
# MAGIC   ROUND(desviacion, 0) AS std_sucursal,
# MAGIC   ROUND((ventas - promedio) / desviacion, 2) AS z_score,
# MAGIC   CASE 
# MAGIC     WHEN (ventas - promedio) / desviacion > 1.5 THEN 'Outlier Superior'
# MAGIC     WHEN (ventas - promedio) / desviacion < -1.5 THEN 'Outlier Inferior'
# MAGIC   END AS tipo_outlier
# MAGIC FROM (
# MAGIC   SELECT 
# MAGIC     sucursal_nombre, zona, fecha, ventas,
# MAGIC     AVG(ventas) OVER (PARTITION BY sucursal_id) AS promedio,
# MAGIC     STDDEV(ventas) OVER (PARTITION BY sucursal_id) AS desviacion
# MAGIC   FROM pandito_ds.default.ventas_mensuales_mendoza_h3
# MAGIC ) sub
# MAGIC WHERE ABS((ventas - promedio) / desviacion) > 1.5;
# MAGIC
# MAGIC SELECT * FROM pandito_ds.default.outliers_ventas
# MAGIC ORDER BY ABS(z_score) DESC;
# MAGIC
# MAGIC -- 5️⃣  VERIFICAR OBJETOS CREADOS
# MAGIC SHOW TABLES IN pandito_ds.default;

# COMMAND ----------

# DBTITLE 1,🎓 Conclusiones
# MAGIC %md
# MAGIC ## 🎓 Conclusiones
# MAGIC
# MAGIC ### ✅ Lo que aprendiste
# MAGIC
# MAGIC 1. **CREATE VIEW** (vistas SQL que reutilizan la lógica sin duplicar datos)
# MAGIC 2. **Unity Catalog** (jerarquía: catálogo → schema → tabla)
# MAGIC 3. **CREATE TABLE AS SELECT** (materializar consultas como tablas físicas)
# MAGIC 4. **GRANT/REVOKE** (permisos por tabla, schema y catálogo)
# MAGIC 5. **Gobernanza de datos** (quién ve qué, por escrito)
# MAGIC 6. **Data layer empresarial** (vistas de KPIs, resúmenes y crecimiento)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎉 ¡Felicitaciones! Completaste el módulo 14
# MAGIC
# MAGIC Ya dominas:
# MAGIC
# MAGIC ✅ Escribir SELECT, WHERE, ORDER BY y funciones agregadas.   
# MAGIC ✅ Agrupar con GROUP BY, HAVING y CASE WHEN.   
# MAGIC ✅ Combinar tablas con JOINs, subconsultas y CTEs.   
# MAGIC ✅ Crear vistas y tablas con CREATE VIEW y CTAS.   
# MAGIC ✅ Gestionar permisos con GRANT y REVOKE en Unity Catalog.   
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 💪 Reto final del módulo 14
# MAGIC
# MAGIC **Proyecto integrador:**
# MAGIC
# MAGIC ✅ Consulta ventas de Los Andes Market con SELECT, WHERE y ORDER BY.   
# MAGIC ✅ Construye el dashboard de KPIs por sucursal con GROUP BY y CASE WHEN.   
# MAGIC ✅ Concilia libro vs extracto con un LEFT JOIN y un CTE.   
# MAGIC ✅ Publica una vista de KPIs y otorga SELECT a un compañero.   
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC
# MAGIC <div style="background: linear-gradient(90deg, #2563eb 0%, #60a5fa 100%); padding: 20px; border-radius: 10px; color: white; text-align: center;">
# MAGIC   <h3>🔒 ¡Módulo 14 Completado!</h3>
# MAGIC </div>