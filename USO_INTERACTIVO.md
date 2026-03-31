# 🎯 Guía de Uso - Aplicación Interactiva de Web Scraping

## 🚀 Inicio Rápido

La aplicación interactiva configura automáticamente el scraping según tu caso de uso.

### Opción 1: Script de Inicio

```bash
cd web_scraper
./run.sh
```

### Opción 2: Python Directo

```bash
cd web_scraper
python3 scraper_app.py
```

---

## 📋 Flujo de la Aplicación

### Paso 1: Seleccionar Caso de Uso

La aplicación te preguntará cuál es tu objetivo:

```
¿Cuál es tu objetivo para extraer datos de la web?

1. 🤖 RAG (Retrieval-Augmented Generation)
2. 📊 Análisis de Datos
3. 🔄 Integración API/Sistema
4. 📁 Archivo General
5. ❌ Salir
```

#### Opción 1: RAG (Retrieval-Augmented Generation) 🤖

**Cuándo usar:**
- Estás construyendo un chatbot o asistente de IA
- Necesitas alimentar un sistema RAG (LangChain, LlamaIndex)
- Vas a usar vector databases (Pinecone, Weaviate, Chroma)
- Quieres búsqueda semántica

**Configuración automática:**
- ✅ Formato: JSONL (JSON Lines)
- ✅ IDs únicos para deduplicación
- ✅ Metadatos ricos (autor, tags, fecha, idioma)
- ✅ Contenido enriquecido con contexto
- ✅ Spider optimizado: `quotes_rag`

**Resultado:**
```
output/quotes_rag.jsonl
```

**Ejemplo de documento:**
```json
{
  "id": "abc123...",
  "content": "The world as we have created it...",
  "metadata": {
    "author": "Albert Einstein",
    "tags": ["change", "thinking"],
    "source": "quotes.toscrape.com",
    "language": "en"
  },
  "enriched_content": "Quote by Albert Einstein. The world..."
}
```

#### Opción 2: Análisis de Datos 📊

**Cuándo usar:**
- Necesitas analizar datos en Excel
- Vas a usar Pandas o R
- Quieres crear visualizaciones
- Necesitas formato tabular

**Configuración automática:**
- ✅ Formato: CSV
- ✅ Compatible con Excel
- ✅ Fácil de importar en herramientas de BI
- ✅ Spider: `quotes`

**Resultado:**
```
output/quotes_TIMESTAMP.csv
```

#### Opción 3: Integración API/Sistema 🔄

**Cuándo usar:**
- Vas a integrar con una API REST
- Necesitas procesar datos en tu aplicación
- Quieres formato estructurado y legible
- Trabajas con JavaScript/Node.js

**Configuración automática:**
- ✅ Formato: JSON
- ✅ Estructurado y legible
- ✅ Fácil de parsear en cualquier lenguaje
- ✅ Spider: `quotes`

**Resultado:**
```
output/quotes_TIMESTAMP.json
```

#### Opción 4: Archivo General 📁

**Cuándo usar:**
- Necesitas respaldo de datos
- Quieres documentación
- No tienes un caso de uso específico
- Quieres elegir el formato manualmente

**Configuración automática:**
- ✅ Puedes elegir: JSON, CSV, XML, o JSONL
- ✅ Spider: `quotes`

---

### Paso 2: Seleccionar Sitio Web

```
🕷️  Selecciona el sitio web a scrapear:

1. Quotes to Scrape (Demo - Citas inspiracionales)
   URL: https://quotes.toscrape.com/
   Datos: Citas, autores, tags

2. Personalizado (Proporcionar URL)
```

**Opción 1: Demo (Recomendado para empezar)**
- Sitio diseñado para practicar scraping
- Spider ya configurado
- Funciona inmediatamente

**Opción 2: Personalizado**
- Necesitarás crear un spider específico
- Consulta EJEMPLOS.md para aprender cómo

---

### Paso 3: Confirmar y Ejecutar

La aplicación mostrará un resumen de la configuración:

```
✅ CONFIGURACIÓN SELECCIONADA
----------------------------------------------------------------------
Caso de uso: 🤖 RAG (Retrieval-Augmented Generation)
Formato de salida: JSONL

🎯 Optimizaciones para RAG:
  ✓ Formato JSONL (1 documento por línea)
  ✓ IDs únicos para deduplicación
  ✓ Metadatos ricos (autor, tags, fecha, idioma)
  ✓ Contenido enriquecido con contexto
  ✓ Listo para vector databases
----------------------------------------------------------------------

¿Deseas continuar con el scraping? (s/n):
```

Confirma con `s` o `si` para iniciar el scraping.

---

### Paso 4: Resultados

Una vez completado, verás:

```
✅ SCRAPING COMPLETADO EXITOSAMENTE
======================================================================

📁 Archivo generado: output/quotes_rag.jsonl
📊 Tamaño del archivo: 45,678 bytes

🎯 PRÓXIMOS PASOS:
----------------------------------------------------------------------

📚 Para usar los datos en tu sistema RAG:

1. Con LangChain:
   from langchain.document_loaders import JSONLoader
   loader = JSONLoader('output/quotes_rag.jsonl', jq_schema='.content')
   documents = loader.load()

2. Con LlamaIndex:
   from llama_index import SimpleDirectoryReader
   documents = SimpleDirectoryReader('output').load_data()

3. Consulta RAG_CONFIGURATION.md para más ejemplos
----------------------------------------------------------------------
```

---

## 🎨 Ejemplos de Uso Completo

### Ejemplo 1: Scraping para RAG

```bash
cd web_scraper
python3 scraper_app.py
```

**Interacción:**
```
Selecciona una opción (1-5): 1
Selecciona una opción (1-2): 1
¿Deseas continuar con el scraping? (s/n): s
```

**Resultado:** `output/quotes_rag.jsonl` optimizado para RAG

---

### Ejemplo 2: Scraping para Análisis

```bash
cd web_scraper
python3 scraper_app.py
```

**Interacción:**
```
Selecciona una opción (1-5): 2
Selecciona una opción (1-2): 1
¿Deseas continuar con el scraping? (s/n): s
```

**Resultado:** `output/quotes_TIMESTAMP.csv` listo para Excel

---

### Ejemplo 3: Scraping para API

```bash
cd web_scraper
python3 scraper_app.py
```

**Interacción:**
```
Selecciona una opción (1-5): 3
Selecciona una opción (1-2): 1
¿Deseas continuar con el scraping? (s/n): s
```

**Resultado:** `output/quotes_TIMESTAMP.json` para tu API

---

## 🔄 Realizar Múltiples Scrapings

Al finalizar un scraping, la aplicación pregunta:

```
¿Deseas realizar otro scraping? (s/n):
```

- **s/si**: Vuelve al menú principal
- **n/no**: Sale de la aplicación

---

## 💡 Tips y Mejores Prácticas

### 1. Para RAG
- ✅ Usa la opción 1 (RAG)
- ✅ El formato JSONL es el más eficiente
- ✅ Los metadatos mejoran la recuperación
- ✅ Consulta RAG_CONFIGURATION.md para integración

### 2. Para Análisis
- ✅ Usa la opción 2 (Análisis de Datos)
- ✅ CSV es compatible con Excel y Pandas
- ✅ Fácil de visualizar en Power BI

### 3. Para APIs
- ✅ Usa la opción 3 (Integración API)
- ✅ JSON es universal y fácil de parsear
- ✅ Funciona en cualquier lenguaje

### 4. Personalización
- 📖 Lee EJEMPLOS.md para crear spiders personalizados
- 🔧 Modifica los spiders existentes según tus necesidades
- 📚 Consulta la documentación de Scrapy

---

## 🐛 Solución de Problemas

### Error: "scrapy: command not found"

**Solución:**
```bash
pip install scrapy
# o
pip3 install scrapy
```

### Error: "No module named 'scrapy'"

**Solución:**
```bash
python3 -m pip install scrapy
```

### La aplicación no inicia

**Verificar:**
1. Estás en el directorio correcto: `cd web_scraper`
2. Python 3 está instalado: `python3 --version`
3. Scrapy está instalado: `scrapy version`

### No se generan archivos

**Verificar:**
1. El directorio `output/` existe (se crea automáticamente)
2. Tienes permisos de escritura
3. Revisa los logs para errores

---

## 📚 Recursos Adicionales

- **README.md**: Documentación completa del proyecto
- **GUIA_RAPIDA.md**: Inicio rápido en 3 pasos
- **EJEMPLOS.md**: 15 ejemplos prácticos de uso
- **RAG_CONFIGURATION.md**: Guía completa para casos de uso RAG

---

## 🎓 Próximos Pasos

1. ✅ Ejecuta la aplicación y prueba cada caso de uso
2. 📖 Lee RAG_CONFIGURATION.md si trabajas con IA
3. 🔧 Personaliza los spiders según tus necesidades
4. 🚀 Crea tus propios spiders para otros sitios web

---

**¿Necesitas ayuda?** Consulta la documentación o los ejemplos incluidos.