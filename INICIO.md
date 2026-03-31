# 🕷️ Bienvenido a Web Scraper con Scrapy

## 🎯 ¿Qué es esta aplicación?

Una herramienta completa de web scraping que **configura automáticamente** el proceso de extracción según tu caso de uso.

---

## ⚡ Inicio en 30 Segundos

```bash
cd web_scraper
./run.sh
```

**¡Eso es todo!** La aplicación te guiará paso a paso.

---

## 🎨 ¿Qué puedes hacer?

### 1. 🤖 Scraping para RAG (IA y Chatbots)
- Formato optimizado: **JSONL**
- Metadatos ricos para mejor recuperación
- Compatible con: LangChain, LlamaIndex, vector databases
- **Ideal para:** Sistemas de IA, chatbots, búsqueda semántica

### 2. 📊 Scraping para Análisis de Datos
- Formato optimizado: **CSV**
- Compatible con Excel, Pandas, Power BI
- **Ideal para:** Análisis estadístico, visualizaciones, reportes

### 3. 🔄 Scraping para APIs
- Formato optimizado: **JSON**
- Estructurado y universal
- **Ideal para:** Integración con sistemas, REST APIs, aplicaciones web

### 4. 📁 Scraping General
- Múltiples formatos: JSON, CSV, XML, JSONL
- **Ideal para:** Respaldos, documentación, archivos

---

## 📖 Documentación Disponible

| Archivo | Descripción | Cuándo Leer |
|---------|-------------|-------------|
| **USO_INTERACTIVO.md** | 🎯 Guía completa de la app interactiva | **EMPIEZA AQUÍ** |
| **GUIA_RAPIDA.md** | ⚡ Inicio rápido en 3 pasos | Para uso básico |
| **RAG_CONFIGURATION.md** | 🤖 Configuración para RAG | Si trabajas con IA |
| **EJEMPLOS.md** | 📚 15 ejemplos prácticos | Para personalizar |
| **README.md** | 📖 Documentación completa | Referencia general |

---

## 🚀 Flujo de Trabajo

```
1. Ejecutar aplicación
   └─> ./run.sh

2. Seleccionar caso de uso
   └─> RAG / Análisis / API / General

3. Elegir sitio web
   └─> Demo o Personalizado

4. Confirmar y ejecutar
   └─> ¡Listo!

5. Usar los datos
   └─> Archivos en output/
```

---

## 💡 Casos de Uso Reales

### Ejemplo 1: Chatbot con RAG
```bash
./run.sh
# Selecciona: 1 (RAG)
# Selecciona: 1 (Demo)
# Confirma: s

# Resultado: output/quotes_rag.jsonl
# Úsalo con LangChain o LlamaIndex
```

### Ejemplo 2: Dashboard de Análisis
```bash
./run.sh
# Selecciona: 2 (Análisis)
# Selecciona: 1 (Demo)
# Confirma: s

# Resultado: output/quotes_TIMESTAMP.csv
# Ábrelo en Excel o Pandas
```

### Ejemplo 3: API REST
```bash
./run.sh
# Selecciona: 3 (API)
# Selecciona: 1 (Demo)
# Confirma: s

# Resultado: output/quotes_TIMESTAMP.json
# Úsalo en tu API
```

---

## 🎓 Aprende Más

### Para Principiantes
1. Lee **USO_INTERACTIVO.md**
2. Ejecuta la aplicación con el sitio demo
3. Experimenta con diferentes casos de uso

### Para Usuarios Avanzados
1. Lee **EJEMPLOS.md** para personalización
2. Crea tus propios spiders
3. Modifica la configuración según tus necesidades

### Para Casos de Uso RAG
1. Lee **RAG_CONFIGURATION.md**
2. Entiende el formato JSONL optimizado
3. Integra con tu framework favorito

---

## 🔧 Requisitos

- Python 3.7+
- Scrapy 2.14+

**Instalación:**
```bash
pip install scrapy
```

---

## 📊 Características Principales

✅ **Aplicación Interactiva**: Configura automáticamente según tu caso de uso  
✅ **Optimización para RAG**: Spider especializado con JSONL y metadatos ricos  
✅ **Múltiples Formatos**: JSON, CSV, XML, JSONL  
✅ **Rastreo Responsable**: Respeta robots.txt y usa delays  
✅ **Documentación Completa**: 5 guías detalladas en español  
✅ **Ejemplos Prácticos**: 15+ ejemplos de uso  
✅ **Listo para Producción**: Código probado y documentado  

---

## 🎯 Próximos Pasos

1. **Ejecuta la aplicación**: `./run.sh`
2. **Prueba el sitio demo**: Selecciona opción 1 en el menú
3. **Elige tu caso de uso**: RAG, Análisis, API, o General
4. **Revisa los resultados**: Archivos en `output/`
5. **Lee la documentación**: Según tu necesidad

---

## 🆘 ¿Necesitas Ayuda?

- **Error de instalación**: Lee la sección "Solución de Problemas" en USO_INTERACTIVO.md
- **Personalización**: Consulta EJEMPLOS.md
- **Casos de uso RAG**: Lee RAG_CONFIGURATION.md
- **Referencia general**: Consulta README.md

---

## 🌟 Características Destacadas

### Para Desarrolladores de IA
- 🤖 Spider optimizado para RAG
- 📝 Formato JSONL eficiente
- 🏷️ Metadatos ricos automáticos
- 🔑 IDs únicos para deduplicación
- 🎯 Contenido enriquecido con contexto

### Para Analistas de Datos
- 📊 Exportación directa a CSV
- 📈 Compatible con Excel y Pandas
- 🎨 Listo para visualización
- 📉 Formato tabular estructurado

### Para Desarrolladores de APIs
- 🔄 JSON estructurado
- 🌐 Universal y portable
- ⚡ Fácil de integrar
- 🔌 Compatible con REST APIs

---

## 📞 Recursos

- [Documentación de Scrapy](https://docs.scrapy.org/)
- [Tutorial de Scrapy](https://docs.scrapy.org/en/latest/intro/tutorial.html)
- [Sitio de Práctica](https://quotes.toscrape.com/)

---

**¡Comienza ahora!** 🚀

```bash
cd web_scraper
./run.sh
```

---

*Creado con ❤️ para facilitar el web scraping*