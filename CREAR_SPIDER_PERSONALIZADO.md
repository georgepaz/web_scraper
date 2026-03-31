# 🛠️ Guía: Crear Spider Personalizado

## 🎯 Nuevo Asistente Interactivo

La aplicación ahora incluye un **asistente paso a paso** que te guía para crear spiders personalizados sin necesidad de programar.

---

## 🚀 Cómo Usar el Asistente

### Paso 1: Iniciar la Aplicación

```bash
cd /Users/georgepaz/bin/web_scraper
./run.sh
```

O directamente:
```bash
python3 scraper_app.py
```

### Paso 2: Seleccionar Caso de Uso

Elige tu objetivo (RAG, Análisis, API, etc.)

### Paso 3: Elegir "Crear Spider Personalizado"

```
🕷️  Selecciona el sitio web a scrapear:

1. Quotes to Scrape (Demo)
2. 🛠️  Crear Spider Personalizado (Asistente Interactivo)

Selecciona una opción (1-2): 2
```

---

## 📋 El Asistente te Guiará en 5 Pasos

### Paso 1: URL del Sitio Web

```
📍 Paso 1: URL del Sitio Web
----------------------------------------------------------------------

Ingresa la URL completa del sitio que deseas scrapear.
Ejemplo: https://example.com/productos

URL: https://example.com/productos
✅ URL configurada: https://example.com/productos
✅ Dominio: example.com
```

**Qué hacer:**
- Ingresa la URL completa del sitio
- Debe comenzar con `http://` o `https://`

---

### Paso 2: Nombre del Spider

```
📝 Paso 2: Nombre del Spider
----------------------------------------------------------------------

Elige un nombre descriptivo para tu spider.
Sugerencia: example_com_spider

Nombre del spider [example_com_spider]: productos_spider
✅ Nombre del spider: productos_spider
```

**Qué hacer:**
- Elige un nombre descriptivo
- Solo letras minúsculas y guiones bajos
- Presiona Enter para usar la sugerencia

---

### Paso 3: Campos de Datos

```
📋 Paso 3: Campos de Datos
----------------------------------------------------------------------

¿Qué datos deseas extraer de cada elemento?
Ejemplos: título, precio, descripción, autor, fecha, etc.

Ingresa los nombres de los campos uno por uno.
Presiona Enter sin escribir nada para terminar.

Campo 1: titulo
✅ Campo agregado: titulo
Campo 2: precio
✅ Campo agregado: precio
Campo 3: descripcion
✅ Campo agregado: descripcion
Campo 4: [Enter para terminar]

✅ Total de campos: 3
Campos: titulo, precio, descripcion
```

**Qué hacer:**
- Define qué datos quieres extraer
- Un campo por línea
- Presiona Enter sin escribir para terminar
- Mínimo 1 campo requerido

---

### Paso 4: Selectores CSS

```
🎯 Paso 4: Selectores CSS
----------------------------------------------------------------------

Ahora necesitas proporcionar los selectores CSS para extraer cada campo.

💡 Tips para encontrar selectores:
   1. Abre la página en tu navegador
   2. Click derecho en el elemento → Inspeccionar
   3. Click derecho en el HTML → Copy → Copy selector

📚 Ejemplos de selectores:
   - Clase: .producto-titulo
   - ID: #precio
   - Atributo: [data-price]
   - Jerarquía: div.card h2.title
```

#### 4.1: Selector del Contenedor

```
🔍 Selector del Contenedor Principal
----------------------------------------------------------------------
Primero, necesitamos el selector que identifica cada elemento/item completo.
Ejemplo: 'div.producto', 'article.card', 'li.item'

Selector del contenedor: div.producto
✅ Contenedor: div.producto
```

**Qué hacer:**
- Encuentra el selector que envuelve cada item completo
- Ejemplo: si hay 10 productos, este selector debe seleccionar los 10

#### 4.2: Selectores de Campos

```
🔍 Selectores de Campos
----------------------------------------------------------------------
Ahora, para cada campo, proporciona el selector CSS relativo al contenedor.

Campo: titulo
  Selector CSS: h2.titulo
  ¿Qué deseas extraer?
    1. Texto del elemento (::text)
    2. Atributo (::attr(nombre))
  Opción (1-2) [1]: 1
  ✅ titulo: h2.titulo::text

Campo: precio
  Selector CSS: span.precio
  ¿Qué deseas extraer?
    1. Texto del elemento (::text)
    2. Atributo (::attr(nombre))
  Opción (1-2) [1]: 1
  ✅ precio: span.precio::text

Campo: descripcion
  Selector CSS: p.desc
  ¿Qué deseas extraer?
    1. Texto del elemento (::text)
    2. Atributo (::attr(nombre))
  Opción (1-2) [1]: 1
  ✅ descripcion: p.desc::text
```

**Qué hacer:**
- Para cada campo, proporciona el selector CSS
- Elige si quieres extraer texto o un atributo
- Los selectores son relativos al contenedor

---

### Paso 5: Generación del Spider

```
🔨 Paso 5: Generando Spider
----------------------------------------------------------------------

✅ Spider guardado en: web_scraper/spiders/productos_spider.py

📝 Contenido del spider:
----------------------------------------------------------------------
import scrapy

class ProductosSpider(scrapy.Spider):
    name = "productos_spider"
    allowed_domains = ["example.com"]
    start_urls = ["https://example.com/productos"]
    ...
----------------------------------------------------------------------

✅ ¡Spider creado exitosamente!
📁 Archivo: web_scraper/spiders/productos_spider.py
```

**Resultado:**
- Spider generado automáticamente
- Listo para ejecutar
- Optimizado según tu caso de uso (RAG, Análisis, etc.)

---

## 🎨 Ejemplo Completo: Scraping de Productos

### Escenario
Quieres extraer productos de una tienda online.

### Flujo Completo

```bash
# 1. Iniciar aplicación
./run.sh

# 2. Seleccionar caso de uso
Selecciona una opción (1-5): 2  # Análisis de Datos

# 3. Crear spider personalizado
Selecciona una opción (1-2): 2  # Crear Spider Personalizado

# 4. Proporcionar información
URL: https://tienda.com/productos
Nombre del spider: tienda_productos
Campo 1: nombre
Campo 2: precio
Campo 3: imagen
Campo 4: [Enter]

# 5. Selectores CSS
Selector del contenedor: div.producto
Campo nombre: h3.nombre::text
Campo precio: span.precio::text
Campo imagen: img::attr(src)

# 6. Confirmar y ejecutar
¿Deseas continuar con el scraping? (s/n): s

# 7. ¡Listo! Datos extraídos en output/
```

---

## 💡 Tips para Encontrar Selectores CSS

### Método 1: Inspeccionar Elemento (Recomendado)

1. **Abre la página** en Chrome o Firefox
2. **Click derecho** en el elemento que quieres extraer
3. **Selecciona "Inspeccionar"** o "Inspect Element"
4. En el panel de desarrollador:
   - **Click derecho** en el elemento HTML
   - **Copy → Copy selector**
5. **Pega el selector** en la aplicación

### Método 2: Usar la Consola del Navegador

```javascript
// Probar selector en la consola
document.querySelectorAll('div.producto')  // Debe devolver elementos
```

### Método 3: Extensiones de Navegador

- **SelectorGadget** (Chrome): Herramienta visual para selectores
- **ChroPath** (Chrome/Firefox): Genera selectores automáticamente

---

## 📚 Ejemplos de Selectores Comunes

### Por Clase
```css
.producto          /* Clase simple */
.card.producto     /* Múltiples clases */
div.producto       /* Elemento con clase */
```

### Por ID
```css
#precio            /* ID simple */
div#contenedor     /* Elemento con ID */
```

### Por Atributo
```css
[data-price]       /* Tiene atributo */
[href^="https"]    /* Atributo empieza con */
[class*="prod"]    /* Atributo contiene */
```

### Jerarquía
```css
div.card h2        /* Descendiente */
div.card > h2      /* Hijo directo */
div.card + div     /* Hermano adyacente */
```

### Pseudo-selectores
```css
li:first-child     /* Primer hijo */
li:last-child      /* Último hijo */
li:nth-child(2)    /* Segundo hijo */
```

---

## 🔍 Tipos de Extracción

### 1. Texto del Elemento (::text)

Extrae el texto visible del elemento.

```
Selector: h2.titulo
Tipo: 1 (Texto)
Resultado: h2.titulo::text
```

**Ejemplo HTML:**
```html
<h2 class="titulo">Producto Ejemplo</h2>
```
**Extrae:** `"Producto Ejemplo"`

### 2. Atributo (::attr(nombre))

Extrae el valor de un atributo específico.

```
Selector: img.foto
Tipo: 2 (Atributo)
Atributo: src
Resultado: img.foto::attr(src)
```

**Ejemplo HTML:**
```html
<img class="foto" src="/images/producto.jpg" alt="Producto">
```
**Extrae:** `"/images/producto.jpg"`

---

## 🎯 Casos de Uso Específicos

### Para RAG (IA/Chatbots)

El asistente genera automáticamente:
- ✅ Formato JSONL
- ✅ IDs únicos (hash MD5)
- ✅ Metadatos estructurados
- ✅ Campo `content` principal
- ✅ Timestamp de scraping

**Archivo generado:** `output/tu_spider_rag.jsonl`

### Para Análisis de Datos

El asistente genera:
- ✅ Spider básico
- ✅ Extracción simple de campos
- ✅ Compatible con CSV/JSON

**Archivo generado:** `output/tu_spider_TIMESTAMP.csv`

---

## 🐛 Solución de Problemas

### El spider no extrae datos

**Problema:** Selectores incorrectos

**Solución:**
1. Verifica los selectores en la consola del navegador
2. Asegúrate de que el selector del contenedor sea correcto
3. Prueba los selectores uno por uno

### Error: "No se encontraron elementos"

**Problema:** El sitio usa JavaScript para cargar contenido

**Solución:**
- Scrapy no ejecuta JavaScript
- Considera usar Selenium o Playwright
- O busca la API que usa el sitio

### Selectores muy largos

**Problema:** El selector copiado es muy específico

**Solución:**
- Simplifica el selector
- Usa solo la clase o ID principal
- Ejemplo: En vez de `div > div > div.card`, usa `.card`

---

## 📖 Próximos Pasos

1. **Ejecuta el spider** generado
2. **Revisa los datos** extraídos
3. **Ajusta selectores** si es necesario
4. **Consulta EJEMPLOS.md** para personalizaciones avanzadas

---

## 🎓 Recursos Adicionales

- **Selectores CSS**: https://www.w3schools.com/cssref/css_selectors.asp
- **Scrapy Selectors**: https://docs.scrapy.org/en/latest/topics/selectors.html
- **SelectorGadget**: https://selectorgadget.com/

---

**¡El asistente hace todo el trabajo por ti!** 🎉

Solo necesitas proporcionar la URL y los selectores CSS, y la aplicación genera el spider completo automáticamente.