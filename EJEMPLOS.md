# 📚 Ejemplos de Uso - Web Scraper con Scrapy

## Ejemplos Prácticos

### 1. Ejecutar el Spider Básico

```bash
cd web_scraper
scrapy crawl quotes
```

**Resultado**: Extrae 100 citas y las guarda en `output/` en 3 formatos.

---

### 2. Exportar a un Archivo Personalizado

```bash
# Exportar a JSON con nombre personalizado
scrapy crawl quotes -o mis_citas.json

# Exportar a CSV
scrapy crawl quotes -o datos_citas.csv

# Exportar a XML
scrapy crawl quotes -o citas_extraidas.xml

# Exportar a JSON Lines (un objeto por línea)
scrapy crawl quotes -o citas.jl
```

---

### 3. Limitar el Número de Items

Edita `web_scraper/settings.py` y agrega:

```python
CLOSESPIDER_ITEMCOUNT = 20  # Detener después de 20 items
```

O usa la línea de comandos:

```bash
scrapy crawl quotes -s CLOSESPIDER_ITEMCOUNT=20
```

---

### 4. Usar la Shell Interactiva de Scrapy

```bash
scrapy shell "https://quotes.toscrape.com/"
```

Luego en la shell de Python:

```python
# Ver el título de la página
response.css('title::text').get()

# Extraer todas las citas
quotes = response.css('div.quote')
len(quotes)  # Número de citas en la página

# Extraer el texto de la primera cita
quotes[0].css('span.text::text').get()

# Extraer todos los autores
response.css('small.author::text').getall()

# Extraer todos los tags
response.css('div.tags a.tag::text').getall()

# Probar XPath
response.xpath('//span[@class="text"]/text()').getall()
```

---

### 5. Crear un Spider Personalizado

```bash
cd web_scraper
scrapy genspider mi_spider ejemplo.com
```

Esto crea un nuevo spider en `web_scraper/spiders/mi_spider.py`:

```python
import scrapy

class MiSpider(scrapy.Spider):
    name = "mi_spider"
    allowed_domains = ["ejemplo.com"]
    start_urls = ["https://ejemplo.com"]

    def parse(self, response):
        # Tu código de extracción aquí
        pass
```

---

### 6. Extraer Datos con Selectores CSS

```python
# En el método parse() del spider:

# Texto simple
titulo = response.css('h1::text').get()

# Atributo
enlace = response.css('a::attr(href)').get()

# Múltiples elementos
items = response.css('div.item::text').getall()

# Navegación anidada
for producto in response.css('div.producto'):
    nombre = producto.css('h2::text').get()
    precio = producto.css('span.precio::text').get()
    yield {'nombre': nombre, 'precio': precio}
```

---

### 7. Extraer Datos con Selectores XPath

```python
# En el método parse() del spider:

# Texto simple
titulo = response.xpath('//h1/text()').get()

# Atributo
enlace = response.xpath('//a/@href').get()

# Múltiples elementos
items = response.xpath('//div[@class="item"]/text()').getall()

# Condiciones
precios = response.xpath('//span[contains(@class, "precio")]/text()').getall()
```

---

### 8. Seguir Enlaces (Paginación)

```python
def parse(self, response):
    # Extraer datos de la página actual
    for item in response.css('div.item'):
        yield {
            'titulo': item.css('h2::text').get(),
            'descripcion': item.css('p::text').get(),
        }
    
    # Seguir al siguiente enlace
    next_page = response.css('a.next::attr(href)').get()
    if next_page:
        yield response.follow(next_page, self.parse)
```

---

### 9. Configurar User-Agent Personalizado

Edita `web_scraper/settings.py`:

```python
USER_AGENT = 'MiBot (+http://www.midominio.com)'
```

O desde línea de comandos:

```bash
scrapy crawl quotes -s USER_AGENT="MiBot/1.0"
```

---

### 10. Configurar Delays y Concurrencia

En `web_scraper/settings.py`:

```python
# Delay entre peticiones (en segundos)
DOWNLOAD_DELAY = 2

# Número de peticiones concurrentes
CONCURRENT_REQUESTS = 8

# Peticiones concurrentes por dominio
CONCURRENT_REQUESTS_PER_DOMAIN = 2

# Peticiones concurrentes por IP
CONCURRENT_REQUESTS_PER_IP = 2
```

---

### 11. Usar Pipelines para Procesar Datos

Edita `web_scraper/pipelines.py`:

```python
class LimpiarTextoPipeline:
    def process_item(self, item, spider):
        # Limpiar espacios en blanco
        if 'text' in item:
            item['text'] = item['text'].strip()
        if 'author' in item:
            item['author'] = item['author'].strip()
        return item
```

Activa el pipeline en `settings.py`:

```python
ITEM_PIPELINES = {
    'web_scraper.pipelines.LimpiarTextoPipeline': 300,
}
```

---

### 12. Filtrar Items con Condiciones

```python
def parse(self, response):
    for quote in response.css('div.quote'):
        author = quote.css('small.author::text').get()
        
        # Solo extraer citas de Albert Einstein
        if author == 'Albert Einstein':
            yield {
                'text': quote.css('span.text::text').get(),
                'author': author,
                'tags': quote.css('div.tags a.tag::text').getall(),
            }
```

---

### 13. Manejar Errores y Reintentos

En `web_scraper/settings.py`:

```python
# Número de reintentos
RETRY_TIMES = 3

# Códigos HTTP que deben reintentarse
RETRY_HTTP_CODES = [500, 502, 503, 504, 408, 429]

# Timeout de descarga (segundos)
DOWNLOAD_TIMEOUT = 30
```

---

### 14. Exportar con Formato Personalizado

```bash
# JSON con indentación
scrapy crawl quotes -o output.json -t json

# JSON Lines (un objeto por línea)
scrapy crawl quotes -o output.jl -t jsonlines

# CSV con delimitador personalizado
scrapy crawl quotes -o output.csv -t csv
```

---

### 15. Ver Estadísticas Detalladas

```bash
# Nivel INFO (predeterminado)
scrapy crawl quotes

# Nivel DEBUG (muy detallado)
scrapy crawl quotes -L DEBUG

# Nivel WARNING (solo advertencias y errores)
scrapy crawl quotes -L WARNING

# Guardar logs en archivo
scrapy crawl quotes --logfile=scraping.log
```

---

## 🎯 Ejemplo Completo: Spider Personalizado

Aquí hay un ejemplo completo de un spider que extrae productos de un sitio de e-commerce ficticio:

```python
import scrapy

class ProductosSpider(scrapy.Spider):
    name = "productos"
    allowed_domains = ["tienda.ejemplo.com"]
    start_urls = ["https://tienda.ejemplo.com/productos"]
    
    custom_settings = {
        'DOWNLOAD_DELAY': 1,
        'CONCURRENT_REQUESTS_PER_DOMAIN': 2,
    }

    def parse(self, response):
        """Extrae productos de la página de listado"""
        for producto in response.css('div.producto'):
            # Extraer datos básicos
            item = {
                'nombre': producto.css('h3.nombre::text').get(),
                'precio': producto.css('span.precio::text').get(),
                'disponible': producto.css('span.stock::text').get(),
            }
            
            # Seguir al detalle del producto
            detalle_url = producto.css('a::attr(href)').get()
            if detalle_url:
                yield response.follow(
                    detalle_url,
                    callback=self.parse_detalle,
                    meta={'item': item}
                )
        
        # Paginación
        next_page = response.css('a.siguiente::attr(href)').get()
        if next_page:
            yield response.follow(next_page, self.parse)
    
    def parse_detalle(self, response):
        """Extrae información detallada del producto"""
        item = response.meta['item']
        
        # Agregar información adicional
        item['descripcion'] = response.css('div.descripcion::text').get()
        item['categoria'] = response.css('span.categoria::text').get()
        item['imagenes'] = response.css('img.producto::attr(src)').getall()
        item['valoracion'] = response.css('span.rating::text').get()
        
        yield item
```

---

## 💡 Tips y Mejores Prácticas

1. **Siempre prueba tus selectores en la shell primero**
   ```bash
   scrapy shell "URL"
   ```

2. **Usa `get()` para un elemento, `getall()` para múltiples**
   ```python
   titulo = response.css('h1::text').get()      # Un elemento
   items = response.css('li::text').getall()    # Múltiples elementos
   ```

3. **Maneja valores None con valores por defecto**
   ```python
   precio = response.css('span.precio::text').get(default='N/A')
   ```

4. **Usa `response.follow()` para enlaces relativos**
   ```python
   yield response.follow(next_page, self.parse)
   ```

5. **Implementa delays para ser respetuoso**
   ```python
   DOWNLOAD_DELAY = 1  # 1 segundo entre peticiones
   ```

---

## 🔗 Recursos Útiles

- [Documentación de Scrapy](https://docs.scrapy.org/)
- [Selectores CSS](https://www.w3schools.com/cssref/css_selectors.asp)
- [Tutorial de XPath](https://www.w3schools.com/xml/xpath_intro.asp)
- [Quotes to Scrape](http://quotes.toscrape.com/) - Sitio de práctica

---

**¿Tienes más preguntas?** Consulta el [README.md](README.md) para documentación completa.