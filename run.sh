#!/bin/bash
# Script de inicio para la aplicación de web scraping

echo "🕷️  Iniciando aplicación de Web Scraping..."
echo ""

# Verificar que estamos en el directorio correcto
if [ ! -f "scraper_app.py" ]; then
    echo "❌ Error: Debes ejecutar este script desde el directorio web_scraper/"
    exit 1
fi

# Verificar que Scrapy está instalado
if ! command -v scrapy &> /dev/null; then
    echo "❌ Scrapy no está instalado."
    echo "💡 Instálalo con: pip install scrapy"
    exit 1
fi

# Ejecutar la aplicación
python3 scraper_app.py

# Made with Bob
