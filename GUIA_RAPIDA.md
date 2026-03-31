# 🚀 Guía Rápida - Web Scraper con Scrapy

## Inicio Rápido en 3 Pasos

### 1️⃣ Instalar Scrapy
```bash
pip install scrapy
```

### 2️⃣ Navegar al Proyecto
```bash
cd web_scraper
```

### 3️⃣ Ejecutar el Spider
```bash
scrapy crawl quotes
```

¡Listo! Los datos se guardarán en el directorio `output/` en tres formatos: JSON, CSV y XML.

---

## 📊 Resultados

Después de ejecutar el spider, encontrarás:

```
output/
├── quotes.json  ← 100 citas en formato JSON
├── quotes.csv   ← 100 citas en formato CSV
└── quotes.xml   ← 100 citas en formato XML
```

---

## 🎯 Comandos Esenciales

### Ver todos los spiders disponibles
```bash
scrapy list
```

### Ejecutar con logs detallados
```bash
scrapy crawl quotes -L DEBUG
```

### Exportar solo a un formato específico
```bash
# Solo JSON
scrapy crawl quotes -o mi_archivo.json

# Solo CSV
scrapy crawl quotes -o mi_archivo.csv
```

### Probar selectores en la shell interactiva
```bash
scrapy shell "https://quotes.toscrape.com/"
```

---

## 🔧 Personalización Rápida

### Cambiar el sitio web objetivo

Edita `web_scraper/spiders/quotes_spider.py`:

```python
start_urls = ["https://tu-sitio-web.com/"]
```

### Modificar los datos a extraer

En el método `parse()` del spider:

```python
yield {
    'campo1': quote.css('selector1::text').get(),
    'campo2': quote.css('selector2::text').get(),
    # Agrega más campos aquí
}
```

### Cambiar el formato de exportación

Edita `web_scraper/settings.py` en la sección `FEEDS`.

---

## 📖 Estructura de Datos Extraídos

Cada cita contiene:

```json
{
    "text": "Texto de la cita",
    "author": "Nombre del autor",
    "tags": ["tag1", "tag2", "tag3"]
}
```

---

## ⚡ Solución de Problemas Comunes

### Error: "scrapy: command not found"
```bash
# Instala Scrapy
pip install scrapy

# O con pip3
pip3 install scrapy
```

### Error: "No module named 'scrapy'"
```bash
# Verifica que estás usando el Python correcto
python --version
pip --version

# Reinstala Scrapy
pip install --upgrade scrapy
```

### El spider no extrae datos
1. Verifica que estás en el directorio correcto (`web_scraper/`)
2. Verifica tu conexión a internet
3. Ejecuta con logs detallados: `scrapy crawl quotes -L DEBUG`

---

## 📚 Más Información

Para documentación completa, consulta [README.md](README.md)

---

## 💡 Tips

- **Respeta robots.txt**: El spider ya está configurado para hacerlo
- **Usa delays**: Ya configurado con 1 segundo entre peticiones
- **Prueba primero**: Usa `scrapy shell` para probar selectores
- **Revisa los logs**: Proporcionan información valiosa sobre el proceso

---

## 🎓 Próximos Pasos

1. ✅ Ejecuta el spider y revisa los datos extraídos
2. 📝 Lee el README.md completo para entender el código
3. 🔧 Modifica el spider para extraer datos de otro sitio
4. 🚀 Crea tu propio spider desde cero

---

**¿Necesitas ayuda?** Consulta la [documentación oficial de Scrapy](https://docs.scrapy.org/)