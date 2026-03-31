# 🚀 Guía Rápida: Subir a GitHub

## ⚡ Opción 1: Script Automático (Recomendado)

```bash
cd web_scraper
./setup_git.sh
```

El script te guiará paso a paso:
1. ✅ Inicializa Git
2. ✅ Crea el commit inicial
3. ✅ Te pide la URL de tu repositorio de GitHub
4. ✅ Conecta y sube el código automáticamente

---

## 📝 Opción 2: Manual (3 Pasos)

### Paso 1: Crear Repositorio en GitHub

1. Ve a https://github.com/new
2. Nombre: `scrapy-web-scraper`
3. Descripción: `🕷️ Aplicación interactiva de web scraping con Scrapy`
4. **NO marques** "Initialize with README"
5. Clic en "Create repository"

### Paso 2: Configurar Git Local

```bash
cd web_scraper

# Inicializar Git
git init

# Agregar archivos
git add .

# Crear commit
git commit -m "Initial commit: Web Scraper con Scrapy"
```

### Paso 3: Subir a GitHub

Reemplaza `TU_USUARIO` con tu nombre de usuario de GitHub:

```bash
# Conectar con GitHub
git remote add origin https://github.com/TU_USUARIO/scrapy-web-scraper.git

# Renombrar rama
git branch -M main

# Subir código
git push -u origin main
```

---

## ✅ Verificar

1. Refresca tu repositorio en GitHub
2. Deberías ver todos los archivos
3. El README.md se mostrará en la página principal

---

## 🎨 Personalizar en GitHub

### Agregar Topics (Etiquetas)

En tu repositorio, clic en ⚙️ junto a "About" y agrega:
- `scrapy`
- `web-scraping`
- `python`
- `rag`
- `langchain`
- `data-extraction`

### Hacer el Repositorio Público

Si lo creaste privado y quieres hacerlo público:
1. Settings → Danger Zone
2. Change visibility → Make public

---

## 🔄 Actualizar el Proyecto Después

Cuando hagas cambios:

```bash
# Ver cambios
git status

# Agregar cambios
git add .

# Commit
git commit -m "Descripción de los cambios"

# Subir
git push
```

---

## 🆘 Problemas Comunes

### "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/TU_USUARIO/scrapy-web-scraper.git
```

### "failed to push"
```bash
git pull origin main --rebase
git push
```

### Olvidaste el .gitignore
```bash
git rm -r --cached output/*.json output/*.csv
git commit -m "Remove output files"
git push
```

---

## 📖 Documentación Completa

Para más detalles, consulta **GITHUB_SETUP.md**

---

**¡Listo!** Tu proyecto estará en GitHub en minutos. 🎉