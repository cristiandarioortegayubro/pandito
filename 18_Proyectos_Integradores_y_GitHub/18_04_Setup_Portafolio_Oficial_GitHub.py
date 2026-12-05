# Databricks notebook source
# DBTITLE 1,⚡ Portada
# MAGIC %md
# MAGIC # 🚀 Módulo 18 - Notebook 04: Setup Portafolio Oficial GitHub
# MAGIC
# MAGIC ## 📦 Publicación y Portfolio Profesional
# MAGIC
# MAGIC **Libro:** Saliendo de lo Pandito  
# MAGIC **Módulo:** 18 - Proyectos Integradores y GitHub  
# MAGIC **Duración estimada:** 60 minutos  
# MAGIC **Dificultad:** 🟢 Intermedio  
# MAGIC **Plataforma:** Databricks Free Edition
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎯 Objetivos de aprendizaje
# MAGIC
# MAGIC Al finalizar este notebook serás capaz de:
# MAGIC
# MAGIC ✅ **Crear** repositorio profesional en GitHub  
# MAGIC ✅ **Documentar** proyectos con README efectivos  
# MAGIC ✅ **Organizar** portafolio de Data Science  
# MAGIC ✅ **Publicar** notebooks en GitHub  
# MAGIC ✅ **Destacar** en procesos de selección
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 📋 Pre-requisitos
# MAGIC
# MAGIC * ✅ Todos los módulos 01-17 completados  
# MAGIC * ✅ Cuenta de GitHub creada  
# MAGIC * ⚠️ **Opcional:** Conocer Markdown (se explica el formato)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎯 ¿Por qué este notebook?
# MAGIC
# MAGIC **El desafío de la visibilidad:**
# MAGIC - Nadie ve tus notebooks dentro de Databricks
# MAGIC - El portafolio convierte 18 módulos en evidencia profesional
# MAGIC - GitHub es el CV vivo del profesional de datos
# MAGIC
# MAGIC **Con este notebook:**
# MAGIC - Estructuras el repositorio portafolio
# MAGIC - Escribes READMEs profesionales
# MAGIC - Publicas los 3 proyectos integradores
# MAGIC - Activas GitHub Pages y compartes en LinkedIn
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## ⚠️ Regla de Oro
# MAGIC
# MAGIC > **"El README es la portada: si no engancha, no abren el proyecto"**
# MAGIC > 
# MAGIC > Al documentar proyectos:
# MAGIC > * Cada proyecto: problema, tecnologías y resultados con números
# MAGIC > * Screenshots de dashboards: evidencia visual inmediata
# MAGIC > * GitHub Pages: una URL única para compartir
# MAGIC >
# MAGIC > Un portafolio sin resultados medibles es una lista de tecnologías.
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 📖 Contenido del notebook
# MAGIC
# MAGIC 1. **Estructura de portfolio** - Repositorio profesional  
# MAGIC 2. **README profesional** - Presentación que consigue entrevistas  
# MAGIC 3. **Documentación de proyectos** - Los 3 casos integradores  
# MAGIC 4. **GitHub Pages** - Publicación del portfolio  
# MAGIC 5. **Próximos pasos** - Ruta de aprendizaje continua  
# MAGIC 6. **¡Felicitaciones!** - Curso completado

# COMMAND ----------

# DBTITLE 1,✅ Entorno del Proyecto
# MAGIC %md
# MAGIC ## ✅ Entorno del proyecto: cierre del curso
# MAGIC
# MAGIC Este notebook no carga datos de negocio: es la **última parada del libro**, donde preparamos el portafolio profesional en GitHub. La celda siguiente verifica el entorno y resume todo lo completado.
# MAGIC
# MAGIC ### 🔑 Qué hace la siguiente celda
# MAGIC
# MAGIC 1. Verifica que el entorno responde: versión de Pandas y disponibilidad de PySpark
# MAGIC 2. Imprime el **resumen del curso completado**: 18 módulos, ~65 notebooks, 3 proyectos integradores (Auditoría, Cash Flow, Geoespacial) y las tecnologías dominadas
# MAGIC 3. Registra la fecha de finalización
# MAGIC
# MAGIC > 💡 Usa este resumen como inventario al momento de armar el repositorio portafolio: cada ítem listado es material publicable.

# COMMAND ----------

# DBTITLE 1,💾 Verificar Entorno
import pandas as pd
import os
from datetime import datetime

print("💾 VERIFICACIÓN DE ENTORNO")
print("="*70)

print(f"\n✅ Versión de Pandas: {pd.__version__}")
try:
    import pyspark
    print(f"✅ PySpark disponible")
except:
    print("ℹ️  PySpark no disponible")

print(f"\n📊 RESUMEN DEL CURSO COMPLETADO:")
print(f"   • Módulos completados: 18 (01-18)")
print(f"   • Notebooks totales: ~65")
print(f"   • Proyectos integradores: 3 (Auditoría, Cash Flow, Geoespacial)")
print(f"   • Tecnologías: Python, Pandas, PySpark, SQL, Plotly, MLflow, Genie Code")
print(f"   • Fecha de finalización: {datetime.now().strftime('%Y-%m-%d')}")

print("\n" + "="*70)

# COMMAND ----------

# DBTITLE 1,📚 Teoría: Portfolio GitHub
# MAGIC %md
# MAGIC ## 📚 Teoría: Portfolio Profesional en GitHub
# MAGIC
# MAGIC ### 🚀 ¿Por qué un Portfolio?
# MAGIC
# MAGIC **Portfolio = tu carta de presentación profesional:**
# MAGIC
# MAGIC * 💼 **Empleo:** Reclutadores buscan en GitHub
# MAGIC * 🎯 **Credibilidad:** Demuestra skills reales
# MAGIC * 🚀 **Networking:** La comunidad te encuentra
# MAGIC * 💰 **Freelance:** Clientes ven tu trabajo
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 📦 Estructura Recomendada del Portfolio
# MAGIC
# MAGIC ```
# MAGIC tu-usuario.github.io/
# MAGIC ├── README.md              ← Presentación profesional
# MAGIC ├── projects/
# MAGIC │   ├── 01-auditoria/      ← Proyecto de Auditoría
# MAGIC │   │   ├── README.md       ← Descripción del proyecto
# MAGIC │   │   ├── notebook.ipynb  ← Código
# MAGIC │   │   └── images/        ← Screenshots
# MAGIC │   ├── 02-cashflow/       ← Análisis Financiero
# MAGIC │   └── 03-geoespacial/    ← Big Data Geoespacial
# MAGIC ├── skills/                ← Tecnologías dominadas
# MAGIC └── contact/               ← Información de contacto
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 📝 README Profesional: Qué Incluir
# MAGIC
# MAGIC 1. **Título atractivo** - Tu nombre + especialidad
# MAGIC 2. **Bio corta** - Quién eres, qué haces
# MAGIC 3. **Skills destacadas** - Python, SQL, PySpark, ML, etc.
# MAGIC 4. **Proyectos** - 3 mejores con links y descripciones
# MAGIC 5. **Contacto** - Email, LinkedIn
# MAGIC 6. **GitHub Stats** - Contribuciones, repos
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ### 🎓 ¡FELICITACIONES!
# MAGIC
# MAGIC Has completado **Saliendo de lo Pandito v4**:
# MAGIC * ✅ 18 módulos de analítica moderna
# MAGIC * ✅ Python, Pandas, PySpark, SQL, ML
# MAGIC * ✅ Datos reales de Los Andes Market
# MAGIC * ✅ 3 proyectos portfolio-ready
# MAGIC * ✅ Genie Code, Dashboards, MLflow
# MAGIC
# MAGIC **"De Excel a PySpark, de analista a científico de datos"** 🚀

# COMMAND ----------

# DBTITLE 1,💻 Setup Inicial
import os
from datetime import datetime

print("💻 SETUP: PORTAFOLIO GITHUB")
print("="*70)

print("\n🎯 PROYECTOS PARA TU PORTFOLIO:")
projects = [
    {"nombre": "18_01 - Auditoría Automatizada", "skills": "Pandas, NumPy, SciPy, SQL"},
    {"nombre": "18_02 - Análisis Financiero y Cash Flow", "skills": "Pandas, Plotly, SQL"},
    {"nombre": "18_03 - Geoespacial Big Data con H3", "skills": "PySpark, GeoPandas, H3, SQL"}
]
for p in projects:
    print(f"   📁 {p['nombre']}")
    print(f"      Skills: {p['skills']}")

print("\n📋 CHECKLIST PARA PUBLICAR:")
checklist = [
    "1. Crear repo en GitHub: tu-usuario.github.io",
    "2. Clonar repo en Databricks via Git",
    "3. Copiar proyectos (18_01, 18_02, 18_03)",
    "4. Crear README.md profesional",
    "5. Agregar screenshots de dashboards",
    "6. Commit y Push desde Databricks",
    "7. Activar GitHub Pages (Settings > Pages)",
    "8. Compartir URL en LinkedIn"
]
for item in checklist:
    print(f"   {item}")

print(f"\n🎓 ¡FELICITACIONES! Has completado Saliendo de lo Pandito v4")
print(f"   Fecha de finalización: {datetime.now().strftime('%Y-%m-%d')}")
print(f"   📦 18 módulos | ~65 notebooks | 3 proyectos portfolio-ready")
print(f"\n   🚀 De Excel a PySpark, de analista a científico de datos")

print("\n" + "="*70)

# COMMAND ----------

# DBTITLE 1,🎓 Conclusiones
# MAGIC %md
# MAGIC ## 🎓 Conclusiones
# MAGIC
# MAGIC ### ✅ Lo que aprendiste
# MAGIC
# MAGIC 1. **Estructura de portfolio** (proyectos, skills y contacto en un solo repo)
# MAGIC 2. **README profesional** (bio, skills y proyectos con resultados medibles)
# MAGIC 3. **README por proyecto** (problema, tecnologías, resultados, cómo ejecutar)
# MAGIC 4. **Publicación Databricks → GitHub** (Git folder, commit, push, Pages)
# MAGIC 5. **GitHub Pages** (portfolio vivo en una única URL)
# MAGIC 6. **Checklist de publicación** (repo, README, screenshots, Pages, LinkedIn)
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🎉 ¡Felicitaciones! Completaste el módulo 18 — y todo el curso
# MAGIC
# MAGIC **Saliendo de lo Pandito v4:** 18 módulos · ~65 notebooks · 3 proyectos portfolio-ready
# MAGIC
# MAGIC Ya dominas:
# MAGIC
# MAGIC ✅ Python, Pandas, NumPy y SciPy.   
# MAGIC ✅ PySpark, Spark SQL, Delta Lake y ETL automatizado.   
# MAGIC ✅ SQL Editor, Unity Catalog y gobernanza de datos.   
# MAGIC ✅ Plotly, AI/BI Dashboards y Genie Spaces.   
# MAGIC ✅ GeoPandas, H3 y analítica geoespacial.   
# MAGIC ✅ MLflow: regresión, clasificación, clustering y LSTM.   
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 💪 Reto final del curso
# MAGIC
# MAGIC **Tu portafolio profesional:**
# MAGIC
# MAGIC ✅ Crea el repositorio tu-usuario.github.io en GitHub.   
# MAGIC ✅ Documenta los 3 proyectos integradores con README y screenshots.   
# MAGIC ✅ Activa GitHub Pages y comparte la URL en LinkedIn.   
# MAGIC ✅ Sigue practicando: el único límite ahora es tu imaginación.   
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC
# MAGIC <div style="background: linear-gradient(90deg, #2563eb 0%, #60a5fa 100%); padding: 20px; border-radius: 10px; color: white; text-align: center;">
# MAGIC   <h3>🎓 ¡Curso Completado! Saliendo de lo Pandito v4</h3>
# MAGIC   <p style="margin-top: 10px; font-size: 1.1em;">🚀 ¡Felicidades, Cristian! 🎉</p>
# MAGIC </div>