# Web Scraper con Scrapy

Una aplicación de Python que utiliza el framework Scrapy para extraer datos de sitios web públicos.

## 📋 Descripción

Este proyecto es un web scraper completo construido con Scrapy que extrae citas (quotes) del sitio web [quotes.toscrape.com](https://quotes.toscrape.com/). La aplicación demuestra las capacidades fundamentales de Scrapy incluyendo:

- Rastreo de múltiples páginas
- Extracción de datos estructurados
- Exportación de datos en múltiples formatos (JSON, CSV, XML)
- Configuración de políticas de rastreo responsable
- **Aplicación Interactiva**: Interfaz de línea de comandos que configura automáticamente el scraping según tu caso de uso
- **Optimización para RAG**: Spider especializado con formato JSONL y metadatos ricos para sistemas de IA

## 🚀 Características

- **Spider Configurable**: Spider personalizado que extrae texto de citas, autores y tags
- **Paginación Automática**: Sigue automáticamente los enlaces de paginación
- **Múltiples Formatos de Exportación**: Exporta datos en JSON, CSV y XML simultáneamente
- **Rastreo Responsable**: Implementa delays y respeta robots.txt
- **Código Documentado**: Código completamente comentado en español

## 📦 Requisitos

- Python 3.7+
- Scrapy 2.14+

## 🔧 Instalación

1. Clonar o descargar este proyecto

2. Instalar Scrapy:
```bash
pip install scrapy

## ⚡ Inicio Rápido (Aplicación Interactiva)

La forma más fácil de usar esta aplicación es con el script interactivo:

```bash
cd web_scraper
./run.sh
```

O directamente con Python:

```bash
cd web_scraper
python3 scraper_app.py
```

La aplicación te preguntará:
1. **¿Cuál es tu objetivo?** (RAG, Análisis de Datos, API, etc.)
2. **¿Qué sitio web quieres scrapear?**
3. Configurará automáticamente el formato y optimizaciones según tu caso de uso

### Casos de Uso Soportados:

- 🤖 **RAG (Retrieval-Augmented Generation)**: Formato JSONL optimizado para LangChain, LlamaIndex, vector databases
- 📊 **Análisis de Datos**: Formato CSV para Excel, Pandas, Power BI

## 🎯 Uso Manual (Avanzado)

Si prefieres ejecutar los spiders manualmente:

- 🔄 **Integración API**: Formato JSON para REST APIs y aplicaciones web
- 📁 **Archivo General**: Múltiples formatos (JSON, CSV, XML, JSONL)

```

## 📁 Estructura del Proyecto

```
web_scraper/
├── scraper_app.py            # 🎯 Aplicación interactiva principal
├── run.sh                    # Script de inicio rápido
├── scrapy.cfg                # Archivo de configuración de Scrapy
├── README.md                 # Documentación principal
├── GUIA_RAPIDA.md           # Guía de inicio rápido
├── EJEMPLOS.md              # Ejemplos de uso
├── RAG_CONFIGURATION.md     # Configuración para RAG
├── web_scraper/
│   ├── __init__.py
│   ├── items.py              # Definición de items (estructuras de datos)
│   ├── middlewares.py        # Middlewares personalizados
│   ├── pipelines.py          # Pipelines de procesamiento
│   ├── settings.py           # Configuración del proyecto
│   └── spiders/
│       ├── __init__.py
│       ├── quotes_spider.py     # Spider básico (JSON, CSV, XML)
│       └── quotes_rag_spider.py # 🤖 Spider optimizado para RAG
└── output/                   # Directorio de salida (se crea automáticamente)
    ├── quotes.json
    ├── quotes.csv
    └── quotes.xml
```

## 🎯 Uso

### Ejecutar el Spider

Desde el directorio `web_scraper`, ejecuta:

```bash
scrapy crawl quotes
```

Los datos extraídos se guardarán automáticamente en el directorio `output/` en tres formatos:
- `quotes.json` - Formato JSON con indentación
- `quotes.csv` - Formato CSV
- `quotes.xml` - Formato XML

### Ejecutar con Formato Específico

Si prefieres exportar solo a un formato específico, puedes usar:

```bash
# Solo JSON
scrapy crawl quotes -o output/quotes.json

# Solo CSV
scrapy crawl quotes -o output/quotes.csv

# Solo XML
scrapy crawl quotes -o output/quotes.xml
```

### Ver Estadísticas Detalladas

Para ver información detallada durante la ejecución:

```bash
scrapy crawl quotes -L DEBUG
```

## 📊 Datos Extraídos

El spider extrae la siguiente información de cada cita:

| Campo  | Descripción                          | Tipo   |
|--------|--------------------------------------|--------|
| text   | Texto completo de la cita            | string |
| author | Nombre del autor de la cita          | string |
| tags   | Lista de tags asociados a la cita    | array  |

### Ejemplo de Datos Extraídos (JSON)

```json
{
    "text": "The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking.",
    "author": "Albert Einstein",
    "tags": ["change", "deep-thoughts", "thinking", "world"]
}
```

## ⚙️ Configuración

### Configuración de Exportación

La configuración de exportación se encuentra en `web_scraper/settings.py`:

```python
FEEDS = {
    'output/quotes.json': {
        'format': 'json',
        'encoding': 'utf-8',
        'indent': 4,
        'overwrite': True,
    },
    'output/quotes.csv': {
        'format': 'csv',
        'encoding': 'utf-8',
        'overwrite': True,
    },
    'output/quotes.xml': {
        'format': 'xml',
        'encoding': 'utf-8',
        'overwrite': True,
    },
}
```

### Configuración de Rastreo Responsable

```python
ROBOTSTXT_OBEY = True                    # Respeta robots.txt
CONCURRENT_REQUESTS_PER_DOMAIN = 1       # Una petición a la vez por dominio
DOWNLOAD_DELAY = 1                       # 1 segundo de delay entre peticiones
```

## 🛠️ Personalización

### Crear un Nuevo Spider

Para crear un spider para otro sitio web:

```bash
cd web_scraper
scrapy genspider nombre_spider dominio.com
```

### Modificar el Spider Existente

Edita `web_scraper/spiders/quotes_spider.py` para:
- Cambiar la URL objetivo (`start_urls`)
- Modificar los selectores CSS/XPath
- Agregar o quitar campos de extracción
- Personalizar la lógica de paginación

## 📝 Comandos Útiles de Scrapy

```bash
# Listar todos los spiders disponibles
scrapy list

# Ver la configuración actual
scrapy settings --get BOT_NAME

# Ejecutar el spider con shell interactiva
scrapy shell "https://quotes.toscrape.com/"

# Generar un nuevo spider
scrapy genspider example example.com

# Ver versión de Scrapy
scrapy version
```

## 🔍 Depuración

### Shell de Scrapy

Para probar selectores CSS/XPath:

```bash
scrapy shell "https://quotes.toscrape.com/"
```

Luego en la shell:
```python
# Probar selectores CSS
response.css('span.text::text').getall()

# Probar selectores XPath
response.xpath('//span[@class="text"]/text()').getall()
```

## 📚 Recursos Adicionales

- [Documentación Oficial de Scrapy](https://docs.scrapy.org/)
- [Tutorial de Scrapy](https://docs.scrapy.org/en/latest/intro/tutorial.html)
- [Selectores CSS](https://www.w3schools.com/cssref/css_selectors.asp)
- [XPath Tutorial](https://www.w3schools.com/xml/xpath_intro.asp)

## ⚠️ Consideraciones Legales y Éticas

- Siempre respeta el archivo `robots.txt` del sitio web
- No sobrecargues los servidores con demasiadas peticiones
- Verifica los términos de servicio del sitio web antes de hacer scraping
- Usa los datos extraídos de manera responsable y legal
- Considera implementar delays entre peticiones

## 🤝 Contribuciones

Este es un proyecto educativo. Siéntete libre de:
- Reportar bugs
- Sugerir mejoras
- Agregar nuevos spiders
- Mejorar la documentación

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo.

## 👨‍💻 Autor

Creado como proyecto de demostración de web scraping con Scrapy.

---

**Nota**: Este proyecto utiliza [quotes.toscrape.com](https://quotes.toscrape.com/), un sitio web diseñado específicamente para practicar web scraping.