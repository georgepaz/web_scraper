#!/bin/bash
# Script para configurar Git y preparar el proyecto para GitHub

echo "🚀 Configurando Git para el proyecto Web Scraper"
echo "=================================================="
echo ""

# Verificar si Git está instalado
if ! command -v git &> /dev/null; then
    echo "❌ Git no está instalado."
    echo "💡 Instálalo desde: https://git-scm.com/downloads"
    exit 1
fi

echo "✅ Git está instalado"
echo ""

# Verificar si ya es un repositorio Git
if [ -d ".git" ]; then
    echo "⚠️  Este directorio ya es un repositorio Git."
    read -p "¿Deseas reinicializarlo? (s/n): " reinit
    if [ "$reinit" = "s" ] || [ "$reinit" = "S" ]; then
        rm -rf .git
        echo "✅ Repositorio Git eliminado"
    else
        echo "❌ Operación cancelada"
        exit 0
    fi
fi

echo "📝 Inicializando repositorio Git..."
git init
echo "✅ Repositorio Git inicializado"
echo ""

# Configurar usuario Git si no está configurado
if [ -z "$(git config user.name)" ]; then
    echo "⚙️  Configuración de Git"
    read -p "Ingresa tu nombre: " git_name
    read -p "Ingresa tu email: " git_email
    git config user.name "$git_name"
    git config user.email "$git_email"
    echo "✅ Configuración de Git guardada"
    echo ""
fi

echo "📦 Agregando archivos al repositorio..."
git add .
echo "✅ Archivos agregados"
echo ""

echo "💾 Creando commit inicial..."
git commit -m "Initial commit: Web Scraper con Scrapy - Aplicación interactiva con optimización para RAG"
echo "✅ Commit creado"
echo ""

echo "🎯 Configuración de GitHub"
echo "=========================="
echo ""
echo "Ahora necesitas:"
echo "1. Crear un nuevo repositorio en GitHub: https://github.com/new"
echo "2. NO inicialices con README (ya tenemos uno)"
echo "3. Copia la URL del repositorio (ejemplo: https://github.com/usuario/repo.git)"
echo ""

read -p "Ingresa la URL de tu repositorio de GitHub: " repo_url

if [ -z "$repo_url" ]; then
    echo "❌ URL no proporcionada"
    echo "💡 Puedes agregar el remoto manualmente después con:"
    echo "   git remote add origin URL_DEL_REPOSITORIO"
    echo "   git branch -M main"
    echo "   git push -u origin main"
    exit 0
fi

echo ""
echo "🔗 Conectando con GitHub..."
git remote add origin "$repo_url"
echo "✅ Remoto agregado"
echo ""

echo "🌿 Renombrando rama a 'main'..."
git branch -M main
echo "✅ Rama renombrada"
echo ""

echo "📤 ¿Deseas subir el código a GitHub ahora?"
read -p "(s/n): " upload

if [ "$upload" = "s" ] || [ "$upload" = "S" ]; then
    echo ""
    echo "⬆️  Subiendo código a GitHub..."
    git push -u origin main
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "=================================================="
        echo "✅ ¡PROYECTO SUBIDO EXITOSAMENTE A GITHUB!"
        echo "=================================================="
        echo ""
        echo "🎉 Tu proyecto está ahora en: $repo_url"
        echo ""
        echo "📋 Próximos pasos recomendados:"
        echo "1. Visita tu repositorio en GitHub"
        echo "2. Agrega topics: scrapy, web-scraping, python, rag"
        echo "3. Personaliza la descripción"
        echo "4. Considera hacer el repositorio público si quieres compartirlo"
        echo ""
        echo "📖 Consulta GITHUB_SETUP.md para más información"
    else
        echo ""
        echo "❌ Error al subir el código"
        echo "💡 Verifica:"
        echo "   - Que la URL del repositorio sea correcta"
        echo "   - Que tengas permisos para subir al repositorio"
        echo "   - Que hayas iniciado sesión en Git"
        echo ""
        echo "Puedes intentar manualmente con:"
        echo "   git push -u origin main"
    fi
else
    echo ""
    echo "✅ Repositorio configurado localmente"
    echo ""
    echo "Para subir el código más tarde, ejecuta:"
    echo "   git push -u origin main"
fi

echo ""
echo "=================================================="
echo "✅ Configuración completada"
echo "=================================================="

# Made with Bob
