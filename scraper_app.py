#!/usr/bin/env python3
"""
Aplicación Interactiva de Web Scraping
Configura automáticamente el scraping según el caso de uso del usuario
Incluye asistente para crear spiders personalizados
"""

import os
import sys
import subprocess
import re
from datetime import datetime


class SpiderCreator:
    """Asistente para crear spiders personalizados paso a paso"""
    
    def __init__(self, use_case, output_format):
        self.use_case = use_case
        self.output_format = output_format
        self.spider_name = None
        self.target_url = None
        self.domain = None
        self.data_fields = []
        self.selectors = {}
        
    def create_spider_interactive(self):
        """Guía al usuario para crear un spider personalizado"""
        print("\n" + "=" * 70)
        print("🛠️  ASISTENTE PARA CREAR SPIDER PERSONALIZADO")
        print("=" * 70)
        print()
        print("Te guiaré paso a paso para crear tu spider personalizado.")
        print()
        
        # Paso 1: URL del sitio
        if not self._get_target_url():
            return False
        
        # Paso 2: Nombre del spider
        if not self._get_spider_name():
            return False
        
        # Paso 3: Analizar la página
        print("\n📊 Analizando la página...")
        print(f"Abriendo: {self.target_url}")
        print()
        
        # Paso 4: Definir campos a extraer
        if not self._define_data_fields():
            return False
        
        # Paso 5: Obtener selectores CSS
        if not self._get_selectors():
            return False
        
        # Paso 6: Generar el spider
        if not self._generate_spider():
            return False
        
        print("\n✅ ¡Spider creado exitosamente!")
        print(f"📁 Archivo: web_scraper/spiders/{self.spider_name}.py")
        print()
        
        return True
    
    def _get_target_url(self):
        """Obtiene la URL del sitio web"""
        print("📍 Paso 1: URL del Sitio Web")
        print("-" * 70)
        print()
        print("Ingresa la URL completa del sitio que deseas scrapear.")
        print("Ejemplo: https://example.com/productos")
        print()
        
        while True:
            url = input("URL: ").strip()
            
            if not url:
                print("❌ URL no puede estar vacía")
                continue
            
            if not url.startswith(('http://', 'https://')):
                print("❌ URL debe comenzar con http:// o https://")
                continue
            
            self.target_url = url
            
            # Extraer dominio
            match = re.search(r'https?://([^/]+)', url)
            if match:
                self.domain = match.group(1)
            
            print(f"✅ URL configurada: {url}")
            print(f"✅ Dominio: {self.domain}")
            return True
    
    def _get_spider_name(self):
        """Obtiene el nombre del spider"""
        print("\n📝 Paso 2: Nombre del Spider")
        print("-" * 70)
        print()
        print("Elige un nombre descriptivo para tu spider (solo letras minúsculas y guiones bajos).")
        print(f"Sugerencia: {self.domain.replace('.', '_').replace('-', '_')}_spider")
        print()
        
        suggested_name = self.domain.replace('.', '_').replace('-', '_')
        
        while True:
            name = input(f"Nombre del spider [{suggested_name}]: ").strip()
            
            if not name:
                name = suggested_name
            
            # Validar nombre
            if not re.match(r'^[a-z_]+$', name):
                print("❌ El nombre solo puede contener letras minúsculas y guiones bajos")
                continue
            
            # Verificar si ya existe
            spider_path = f"web_scraper/spiders/{name}.py"
            if os.path.exists(spider_path):
                print(f"⚠️  Ya existe un spider con ese nombre: {spider_path}")
                overwrite = input("¿Deseas sobrescribirlo? (s/n): ").strip().lower()
                if overwrite not in ['s', 'si', 'sí', 'y', 'yes']:
                    continue
            
            self.spider_name = name
            print(f"✅ Nombre del spider: {name}")
            return True
    
    def _define_data_fields(self):
        """Define los campos de datos a extraer"""
        print("\n📋 Paso 3: Campos de Datos")
        print("-" * 70)
        print()
        print("¿Qué datos deseas extraer de cada elemento?")
        print("Ejemplos: título, precio, descripción, autor, fecha, etc.")
        print()
        print("Ingresa los nombres de los campos uno por uno.")
        print("Presiona Enter sin escribir nada para terminar.")
        print()
        
        field_num = 1
        while True:
            field = input(f"Campo {field_num}: ").strip().lower()
            
            if not field:
                if len(self.data_fields) == 0:
                    print("❌ Debes definir al menos un campo")
                    continue
                break
            
            # Validar nombre de campo
            if not re.match(r'^[a-z_]+$', field):
                print("❌ El nombre del campo solo puede contener letras minúsculas y guiones bajos")
                continue
            
            if field in self.data_fields:
                print(f"⚠️  El campo '{field}' ya fue agregado")
                continue
            
            self.data_fields.append(field)
            print(f"✅ Campo agregado: {field}")
            field_num += 1
        
        print(f"\n✅ Total de campos: {len(self.data_fields)}")
        print(f"Campos: {', '.join(self.data_fields)}")
        return True
    
    def _get_selectors(self):
        """Obtiene los selectores CSS para cada campo"""
        print("\n🎯 Paso 4: Selectores CSS")
        print("-" * 70)
        print()
        print("Ahora necesitas proporcionar los selectores CSS para extraer cada campo.")
        print()
        print("💡 Tips para encontrar selectores:")
        print("   1. Abre la página en tu navegador")
        print("   2. Click derecho en el elemento → Inspeccionar")
        print("   3. Click derecho en el HTML → Copy → Copy selector")
        print()
        print("📚 Ejemplos de selectores:")
        print("   - Clase: .producto-titulo")
        print("   - ID: #precio")
        print("   - Atributo: [data-price]")
        print("   - Jerarquía: div.card h2.title")
        print()
        
        # Primero, obtener el selector del contenedor principal
        print("🔍 Selector del Contenedor Principal")
        print("-" * 70)
        print("Primero, necesitamos el selector que identifica cada elemento/item completo.")
        print("Ejemplo: 'div.producto', 'article.card', 'li.item'")
        print()
        
        while True:
            container = input("Selector del contenedor: ").strip()
            if container:
                self.selectors['_container'] = container
                print(f"✅ Contenedor: {container}")
                break
            print("❌ El selector del contenedor es obligatorio")
        
        print()
        print("🔍 Selectores de Campos")
        print("-" * 70)
        print("Ahora, para cada campo, proporciona el selector CSS relativo al contenedor.")
        print()
        
        for field in self.data_fields:
            while True:
                print(f"\nCampo: {field}")
                selector = input(f"  Selector CSS: ").strip()
                
                if not selector:
                    print("  ❌ El selector no puede estar vacío")
                    continue
                
                # Preguntar si es texto o atributo
                print("  ¿Qué deseas extraer?")
                print("    1. Texto del elemento (::text)")
                print("    2. Atributo (::attr(nombre))")
                
                extract_type = input("  Opción (1-2) [1]: ").strip() or "1"
                
                if extract_type == "1":
                    selector += "::text"
                elif extract_type == "2":
                    attr = input("  Nombre del atributo (ej: href, src): ").strip()
                    if attr:
                        selector += f"::attr({attr})"
                    else:
                        selector += "::text"
                
                self.selectors[field] = selector
                print(f"  ✅ {field}: {selector}")
                break
        
        print(f"\n✅ Selectores configurados: {len(self.selectors) - 1}")
        return True
    
    def _generate_spider(self):
        """Genera el código del spider"""
        print("\n🔨 Paso 5: Generando Spider")
        print("-" * 70)
        print()
        
        # Determinar si es para RAG
        is_rag = self.use_case == 'rag'
        
        # Generar código del spider
        spider_code = self._create_spider_code(is_rag)
        
        # Guardar el archivo
        spider_path = f"web_scraper/spiders/{self.spider_name}.py"
        
        try:
            with open(spider_path, 'w', encoding='utf-8') as f:
                f.write(spider_code)
            
            print(f"✅ Spider guardado en: {spider_path}")
            print()
            print("📝 Contenido del spider:")
            print("-" * 70)
            print(spider_code[:500] + "..." if len(spider_code) > 500 else spider_code)
            print("-" * 70)
            
            return True
        except Exception as e:
            print(f"❌ Error al guardar el spider: {e}")
            return False
    
    def _create_spider_code(self, is_rag=False):
        """Crea el código del spider"""
        if is_rag:
            return self._create_rag_spider_code()
        else:
            return self._create_basic_spider_code()
    
    def _create_basic_spider_code(self):
        """Crea un spider básico"""
        fields_dict = ",\n            ".join([f"'{field}': item.css('{self.selectors[field]}').get()" for field in self.data_fields])
        
        code = f'''import scrapy


class {self.spider_name.title().replace('_', '')}Spider(scrapy.Spider):
    """
    Spider para extraer datos de {self.domain}
    
    Generado automáticamente por la aplicación de Web Scraping
    Fecha: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    """
    name = "{self.spider_name}"
    allowed_domains = ["{self.domain}"]
    start_urls = ["{self.target_url}"]

    def parse(self, response):
        """
        Extrae datos de la página
        
        Args:
            response: Objeto de respuesta de Scrapy
            
        Yields:
            dict: Diccionario con los datos extraídos
        """
        # Extraer todos los elementos del contenedor
        for item in response.css('{self.selectors["_container"]}'):
            yield {{
            {fields_dict}
            }}
        
        # Paginación (opcional - ajusta según el sitio)
        next_page = response.css('a.next::attr(href)').get()
        if next_page:
            yield response.follow(next_page, self.parse)
'''
        return code
    
    def _create_rag_spider_code(self):
        """Crea un spider optimizado para RAG"""
        import hashlib
        
        # Determinar campo principal para content
        content_field = self.data_fields[0] if self.data_fields else 'text'
        
        # Crear extracción de campos
        field_extractions = "\n            ".join([
            f"{field} = item.css('{self.selectors[field]}').get()"
            for field in self.data_fields
        ])
        
        # Crear metadatos
        metadata_fields = ",\n                ".join([
            f"'{field}': {field}" for field in self.data_fields[1:] if field != content_field
        ])
        
        code = f'''import scrapy
from datetime import datetime
import hashlib


class {self.spider_name.title().replace('_', '')}Spider(scrapy.Spider):
    """
    Spider optimizado para RAG - {self.domain}
    
    Generado automáticamente por la aplicación de Web Scraping
    Fecha: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    
    Optimizado para:
    - Vector databases (Pinecone, Weaviate, Chroma)
    - RAG frameworks (LangChain, LlamaIndex, Haystack)
    - Sistemas de búsqueda semántica
    """
    name = "{self.spider_name}"
    allowed_domains = ["{self.domain}"]
    start_urls = ["{self.target_url}"]
    
    custom_settings = {{
        'FEEDS': {{
            'output/{self.spider_name}_rag.jsonl': {{
                'format': 'jsonlines',
                'encoding': 'utf-8',
                'overwrite': True,
                'indent': None,
            }},
        }},
    }}

    def parse(self, response):
        """
        Extrae datos y los estructura para RAG
        
        Args:
            response: Objeto de respuesta de Scrapy
            
        Yields:
            dict: Documento estructurado para RAG
        """
        for item in response.css('{self.selectors["_container"]}'):
            # Extraer datos
            {field_extractions}
            
            # Generar ID único
            doc_id = hashlib.md5({content_field}.encode('utf-8')).hexdigest() if {content_field} else None
            
            # Crear documento optimizado para RAG
            yield {{
                'id': doc_id,
                'content': {content_field},
                'metadata': {{
                    {metadata_fields},
                    'source': '{self.domain}',
                    'source_url': response.url,
                    'scraped_at': datetime.now().isoformat(),
                    'doc_type': '{self.spider_name}',
                }},
                'version': '1.0',
            }}
        
        # Paginación (opcional - ajusta según el sitio)
        next_page = response.css('a.next::attr(href)').get()
        if next_page:
            yield response.follow(next_page, self.parse)
'''
        return code


class ScraperApp:
    """Aplicación principal de web scraping con configuración interactiva"""
    
    def __init__(self):
        self.use_case = None
        self.target_url = None
        self.output_format = None
        self.spider_name = None
        
    def clear_screen(self):
        """Limpia la pantalla de la terminal"""
        os.system('clear' if os.name != 'nt' else 'cls')
    
    def print_header(self):
        """Imprime el encabezado de la aplicación"""
        self.clear_screen()
        print("=" * 70)
        print("🕷️  APLICACIÓN DE WEB SCRAPING CON SCRAPY")
        print("=" * 70)
        print()
    
    def show_menu(self):
        """Muestra el menú principal"""
        self.print_header()
        print("¿Cuál es tu objetivo para extraer datos de la web?")
        print()
        print("1. 🤖 RAG (Retrieval-Augmented Generation)")
        print("   - Para sistemas de IA y chatbots")
        print("   - Formato optimizado: JSONL con metadatos ricos")
        print("   - Ideal para: LangChain, LlamaIndex, vector databases")
        print()
        print("2. 📊 Análisis de Datos")
        print("   - Para análisis estadístico y visualización")
        print("   - Formato optimizado: CSV")
        print("   - Ideal para: Excel, Pandas, Power BI")
        print()
        print("3. 🔄 Integración API/Sistema")
        print("   - Para integrar con otros sistemas")
        print("   - Formato optimizado: JSON")
        print("   - Ideal para: APIs REST, aplicaciones web")
        print()
        print("4. 📁 Archivo General")
        print("   - Para almacenamiento y respaldo")
        print("   - Formatos: JSON, CSV, XML")
        print("   - Ideal para: documentación, respaldos")
        print()
        print("5. ❌ Salir")
        print()
    
    def get_use_case(self):
        """Obtiene el caso de uso del usuario"""
        while True:
            try:
                choice = input("Selecciona una opción (1-5): ").strip()
                
                if choice == '1':
                    self.use_case = 'rag'
                    self.output_format = 'jsonl'
                    return True
                elif choice == '2':
                    self.use_case = 'analytics'
                    self.output_format = 'csv'
                    return True
                elif choice == '3':
                    self.use_case = 'api'
                    self.output_format = 'json'
                    return True
                elif choice == '4':
                    self.use_case = 'general'
                    self.output_format = self.select_format()
                    return True
                elif choice == '5':
                    print("\n👋 ¡Hasta luego!")
                    return False
                else:
                    print("❌ Opción inválida. Por favor selecciona 1-5.")
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego!")
                return False
    
    def select_format(self):
        """Permite al usuario seleccionar el formato de salida"""
        print("\n📁 Selecciona el formato de salida:")
        print("1. JSON (estructurado, legible)")
        print("2. CSV (tabular, Excel)")
        print("3. XML (estructurado, legacy)")
        print("4. JSONL (streaming, eficiente)")
        
        while True:
            choice = input("\nFormato (1-4): ").strip()
            if choice == '1':
                return 'json'
            elif choice == '2':
                return 'csv'
            elif choice == '3':
                return 'xml'
            elif choice == '4':
                return 'jsonl'
            else:
                print("❌ Opción inválida. Selecciona 1-4.")
    
    def show_configuration(self):
        """Muestra la configuración seleccionada"""
        self.print_header()
        print("✅ CONFIGURACIÓN SELECCIONADA")
        print("-" * 70)
        
        use_case_names = {
            'rag': '🤖 RAG (Retrieval-Augmented Generation)',
            'analytics': '📊 Análisis de Datos',
            'api': '🔄 Integración API/Sistema',
            'general': '📁 Archivo General'
        }
        
        print(f"Caso de uso: {use_case_names.get(self.use_case, 'Desconocido')}")
        print(f"Formato de salida: {self.output_format.upper()}")
        
        if self.use_case == 'rag':
            print("\n🎯 Optimizaciones para RAG:")
            print("  ✓ Formato JSONL (1 documento por línea)")
            print("  ✓ IDs únicos para deduplicación")
            print("  ✓ Metadatos ricos (autor, tags, fecha, idioma)")
            print("  ✓ Contenido enriquecido con contexto")
            print("  ✓ Listo para vector databases")
        elif self.use_case == 'analytics':
            print("\n📊 Optimizaciones para Análisis:")
            print("  ✓ Formato CSV tabular")
            print("  ✓ Compatible con Excel y Pandas")
            print("  ✓ Fácil de importar en herramientas de BI")
        elif self.use_case == 'api':
            print("\n🔄 Optimizaciones para API:")
            print("  ✓ Formato JSON estructurado")
            print("  ✓ Fácil de parsear en cualquier lenguaje")
            print("  ✓ Compatible con REST APIs")
        
        print("-" * 70)
        print()
    
    def select_spider(self):
        """Selecciona el spider apropiado según el caso de uso"""
        print("🕷️  Selecciona el sitio web a scrapear:")
        print()
        print("1. Quotes to Scrape (Demo - Citas inspiracionales)")
        print("   URL: https://quotes.toscrape.com/")
        print("   Datos: Citas, autores, tags")
        print()
        print("2. 🛠️  Crear Spider Personalizado (Asistente Interactivo)")
        print("   Te guiaré paso a paso para crear tu propio spider")
        print()
        
        while True:
            choice = input("Selecciona una opción (1-2): ").strip()
            
            if choice == '1':
                if self.use_case == 'rag':
                    self.spider_name = 'quotes_rag'
                else:
                    self.spider_name = 'quotes'
                self.target_url = 'https://quotes.toscrape.com/'
                return True
            elif choice == '2':
                # Usar el asistente para crear spider personalizado
                creator = SpiderCreator(self.use_case, self.output_format)
                if creator.create_spider_interactive():
                    self.spider_name = creator.spider_name
                    self.target_url = creator.target_url
                    return True
                else:
                    print("\n❌ No se pudo crear el spider")
                    retry = input("¿Deseas intentar de nuevo? (s/n): ").strip().lower()
                    if retry not in ['s', 'si', 'sí', 'y', 'yes']:
                        return False
            else:
                print("❌ Opción inválida. Selecciona 1-2.")
    
    def run_scraper(self):
        """Ejecuta el scraper con la configuración seleccionada"""
        self.print_header()
        print("🚀 EJECUTANDO SCRAPER")
        print("-" * 70)
        print(f"Spider: {self.spider_name}")
        print(f"URL: {self.target_url}")
        print(f"Formato: {self.output_format.upper()}")
        print("-" * 70)
        print()
        
        # Crear directorio de salida si no existe
        output_dir = "output"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # Generar nombre de archivo con timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if self.use_case == 'rag' and self.spider_name.endswith('_rag'):
            # El spider RAG ya tiene configuración interna
            cmd = ['scrapy', 'crawl', self.spider_name]
            output_file = f"{output_dir}/{self.spider_name}.jsonl"
        elif self.use_case == 'rag':
            # Spider personalizado para RAG
            output_file = f"{output_dir}/{self.spider_name}_rag_{timestamp}.{self.output_format}"
            cmd = ['scrapy', 'crawl', self.spider_name]
        else:
            # Para otros spiders, especificar formato de salida
            output_file = f"{output_dir}/{self.spider_name}_{timestamp}.{self.output_format}"
            cmd = ['scrapy', 'crawl', self.spider_name, '-o', output_file, '-t', self.output_format]
        
        print(f"📝 Comando: {' '.join(cmd)}")
        print()
        print("⏳ Extrayendo datos... (esto puede tomar unos segundos)")
        print()
        
        try:
            # Ejecutar Scrapy
            result = subprocess.run(cmd, cwd=os.getcwd(), capture_output=False)
            
            if result.returncode == 0:
                print()
                print("=" * 70)
                print("✅ SCRAPING COMPLETADO EXITOSAMENTE")
                print("=" * 70)
                
                # Mostrar ubicación de archivos
                if self.use_case == 'rag' and self.spider_name.endswith('_rag'):
                    print(f"\n📁 Archivo generado: {output_file}")
                else:
                    print(f"\n📁 Archivo generado: {output_file}")
                
                # Mostrar estadísticas si es posible
                if os.path.exists(output_file):
                    file_size = os.path.getsize(output_file)
                    print(f"📊 Tamaño del archivo: {file_size:,} bytes")
                
                # Mostrar próximos pasos según el caso de uso
                self.show_next_steps()
                
            else:
                print()
                print("❌ Error durante el scraping. Revisa los logs arriba.")
                
        except FileNotFoundError:
            print("❌ Error: Scrapy no está instalado o no se encuentra en el PATH.")
            print("💡 Instala Scrapy con: pip install scrapy")
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
    
    def show_next_steps(self):
        """Muestra los próximos pasos según el caso de uso"""
        print("\n🎯 PRÓXIMOS PASOS:")
        print("-" * 70)
        
        if self.use_case == 'rag':
            print("""
📚 Para usar los datos en tu sistema RAG:

1. Con LangChain:
   from langchain.document_loaders import JSONLoader
   loader = JSONLoader('output/{spider}_rag.jsonl', jq_schema='.content')
   documents = loader.load()

2. Con LlamaIndex:
   from llama_index import SimpleDirectoryReader
   documents = SimpleDirectoryReader('output').load_data()

3. Consulta RAG_CONFIGURATION.md para más ejemplos
            """)
        elif self.use_case == 'analytics':
            print("""
📊 Para analizar los datos:

1. Con Pandas:
   import pandas as pd
   df = pd.read_csv('output/{spider}_TIMESTAMP.csv')
   print(df.describe())

2. Con Excel:
   - Abre el archivo CSV directamente en Excel
   - Crea tablas dinámicas y gráficos

3. Consulta EJEMPLOS.md para más opciones
            """)
        elif self.use_case == 'api':
            print("""
🔄 Para usar los datos en tu API:

1. Con Python:
   import json
   with open('output/{spider}_TIMESTAMP.json') as f:
       data = json.load(f)

2. Con Node.js:
   const data = require('./output/{spider}_TIMESTAMP.json');

3. Consulta EJEMPLOS.md para más integraciones
            """)
        
        print("-" * 70)
    
    def run(self):
        """Ejecuta la aplicación principal"""
        try:
            # Mostrar menú y obtener caso de uso
            self.show_menu()
            if not self.get_use_case():
                return
            
            # Mostrar configuración
            self.show_configuration()
            
            # Seleccionar spider
            if not self.select_spider():
                return
            
            # Confirmar ejecución
            print()
            confirm = input("¿Deseas continuar con el scraping? (s/n): ").strip().lower()
            if confirm not in ['s', 'si', 'sí', 'y', 'yes']:
                print("\n❌ Operación cancelada.")
                return
            
            # Ejecutar scraper
            self.run_scraper()
            
            # Preguntar si desea hacer otro scraping
            print()
            another = input("\n¿Deseas realizar otro scraping? (s/n): ").strip().lower()
            if another in ['s', 'si', 'sí', 'y', 'yes']:
                self.run()
            else:
                print("\n👋 ¡Gracias por usar la aplicación!")
                
        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta luego!")
        except Exception as e:
            print(f"\n❌ Error inesperado: {e}")
            print("💡 Consulta la documentación o reporta el error.")


def main():
    """Función principal"""
    app = ScraperApp()
    app.run()


if __name__ == "__main__":
    main()

# Made with Bob
