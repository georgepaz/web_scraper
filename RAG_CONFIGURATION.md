# 🤖 Configuración Óptima para RAG (Retrieval-Augmented Generation)

## 📋 Formato Recomendado: JSON Lines (JSONL)

Para casos de uso RAG, el formato **JSON Lines (JSONL)** es el más recomendado por las siguientes razones:

### ✅ Ventajas de JSONL para RAG:

1. **Procesamiento Incremental**: Cada línea es un documento independiente
2. **Eficiencia de Memoria**: No necesitas cargar todo el archivo en memoria
3. **Streaming**: Puedes procesar documentos uno por uno
4. **Compatibilidad**: Soportado por la mayoría de frameworks RAG (LangChain, LlamaIndex, Haystack)
5. **Fácil Indexación**: Cada línea = un documento en tu vector store
6. **Append-Friendly**: Puedes agregar nuevos documentos sin reescribir todo

## 🎯 Configuración Optimizada para RAG

### Opción 1: Configurar en settings.py

Edita `web_scraper/settings.py` y reemplaza la sección `FEEDS`:

```python
# Configuración optimizada para RAG
FEEDS = {
    'output/quotes_rag.jsonl': {
        'format': 'jsonlines',
        'encoding': 'utf-8',
        'overwrite': True,
        'indent': None,  # Sin indentación para JSONL
    },
}
```

### Opción 2: Usar desde Línea de Comandos

```bash
# Exportar a JSONL
scrapy crawl quotes -o output/quotes_rag.jsonl

# O con formato explícito
scrapy crawl quotes -o output/quotes_rag.jsonl -t jsonlines
```

## 📊 Estructura de Datos para RAG

### Formato Actual (Básico)
```json
{"text": "The world as we have created it...", "author": "Albert Einstein", "tags": ["change", "deep-thoughts"]}
```

### Formato Mejorado para RAG

Modifica el spider para incluir metadatos adicionales útiles para RAG:

```python
# En web_scraper/spiders/quotes_spider.py

def parse(self, response):
    for quote in response.css('div.quote'):
        yield {
            # Contenido principal (para embedding)
            'content': quote.css('span.text::text').get(),
            
            # Metadatos (para filtrado y contexto)
            'metadata': {
                'author': quote.css('small.author::text').get(),
                'tags': quote.css('div.tags a.tag::text').getall(),
                'source_url': response.url,
                'scraped_at': datetime.now().isoformat(),
                'doc_type': 'quote',
            },
            
            # ID único (útil para deduplicación)
            'id': hashlib.md5(
                quote.css('span.text::text').get().encode()
            ).hexdigest(),
        }
```

## 🔧 Spider Optimizado para RAG

Aquí está un spider completo optimizado para RAG:

```python
import scrapy
from datetime import datetime
import hashlib

class QuotesRagSpider(scrapy.Spider):
    """Spider optimizado para casos de uso RAG"""
    name = "quotes_rag"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]
    
    custom_settings = {
        'FEEDS': {
            'output/quotes_rag.jsonl': {
                'format': 'jsonlines',
                'encoding': 'utf-8',
                'overwrite': True,
            },
        },
    }

    def parse(self, response):
        for quote in response.css('div.quote'):
            text = quote.css('span.text::text').get()
            author = quote.css('small.author::text').get()
            tags = quote.css('div.tags a.tag::text').getall()
            
            # Crear documento optimizado para RAG
            yield {
                # Campo principal para embedding
                'content': text,
                
                # Metadatos estructurados
                'metadata': {
                    'author': author,
                    'tags': tags,
                    'source': 'quotes.toscrape.com',
                    'source_url': response.url,
                    'scraped_at': datetime.now().isoformat(),
                    'doc_type': 'quote',
                    'language': 'en',
                },
                
                # ID único para deduplicación
                'id': hashlib.md5(text.encode()).hexdigest(),
                
                # Texto enriquecido (opcional, para mejor contexto)
                'enriched_content': f'Quote by {author}: {text}',
            }
        
        # Paginación
        next_page = response.css('li.next a::attr(href)').get()
        if next_page:
            yield response.follow(next_page, self.parse)
```

## 📚 Integración con Frameworks RAG

### LangChain

```python
from langchain.document_loaders import JSONLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings

# Cargar documentos desde JSONL
loader = JSONLoader(
    file_path='output/quotes_rag.jsonl',
    jq_schema='.content',
    content_key='content',
    metadata_func=lambda record, metadata: record.get('metadata', {})
)

documents = loader.load()

# Crear embeddings y vector store
embeddings = OpenAIEmbeddings()
vectorstore = Chroma.from_documents(documents, embeddings)
```

### LlamaIndex

```python
from llama_index import SimpleDirectoryReader, VectorStoreIndex
from llama_index.readers import JSONReader

# Cargar documentos
reader = JSONReader()
documents = reader.load_data('output/quotes_rag.jsonl')

# Crear índice
index = VectorStoreIndex.from_documents(documents)
```

### Haystack

```python
from haystack.document_stores import InMemoryDocumentStore
from haystack.nodes import EmbeddingRetriever
import json

# Cargar documentos desde JSONL
documents = []
with open('output/quotes_rag.jsonl', 'r') as f:
    for line in f:
        doc = json.loads(line)
        documents.append({
            'content': doc['content'],
            'meta': doc['metadata']
        })

# Crear document store
document_store = InMemoryDocumentStore()
document_store.write_documents(documents)
```

## 🎨 Comparación de Formatos

| Formato | RAG Score | Ventajas | Desventajas |
|---------|-----------|----------|-------------|
| **JSONL** | ⭐⭐⭐⭐⭐ | Streaming, eficiente, estándar | Menos legible |
| JSON | ⭐⭐⭐ | Legible, estructurado | Carga completa en memoria |
| CSV | ⭐⭐ | Simple, Excel-compatible | Limitado para datos anidados |
| XML | ⭐ | Estructurado | Verboso, lento |

## 💡 Mejores Prácticas para RAG

### 1. Incluye Metadatos Ricos
```python
'metadata': {
    'author': 'Albert Einstein',
    'tags': ['science', 'philosophy'],
    'date': '2024-01-01',
    'source': 'quotes.toscrape.com',
    'language': 'en',
    'category': 'inspirational',
}
```

### 2. Usa IDs Únicos
```python
import hashlib
'id': hashlib.md5(content.encode()).hexdigest()
```

### 3. Enriquece el Contenido
```python
# Agregar contexto adicional
'enriched_content': f'{title}. {content}. By {author}.'
```

### 4. Normaliza el Texto
```python
def clean_text(text):
    return text.strip().replace('\n', ' ').replace('  ', ' ')
```

### 5. Incluye Timestamps
```python
from datetime import datetime
'scraped_at': datetime.now().isoformat()
```

## 🚀 Ejemplo Completo de Uso

### 1. Ejecutar el Spider
```bash
cd web_scraper
scrapy crawl quotes -o output/quotes_rag.jsonl -t jsonlines
```

### 2. Verificar el Formato
```bash
# Ver las primeras 3 líneas
head -n 3 output/quotes_rag.jsonl

# Contar documentos
wc -l output/quotes_rag.jsonl
```

### 3. Procesar con Python
```python
import json

# Leer documentos uno por uno (eficiente)
with open('output/quotes_rag.jsonl', 'r') as f:
    for line in f:
        doc = json.loads(line)
        print(f"Content: {doc['content']}")
        print(f"Author: {doc['metadata']['author']}")
        print("---")
```

## 📊 Estructura Recomendada del Documento

```json
{
  "id": "abc123...",
  "content": "Texto principal para embedding",
  "metadata": {
    "author": "Autor",
    "source": "URL o fuente",
    "date": "2024-01-01",
    "tags": ["tag1", "tag2"],
    "language": "en",
    "doc_type": "quote"
  },
  "enriched_content": "Texto con contexto adicional"
}
```

## 🔍 Ventajas Específicas para RAG

1. **Chunking Natural**: Cada cita es un chunk perfecto
2. **Metadatos para Filtrado**: Filtra por autor, tags, fecha
3. **Deduplicación**: IDs únicos previenen duplicados
4. **Contexto Rico**: Metadatos mejoran la relevancia
5. **Escalabilidad**: JSONL maneja millones de documentos

## 📖 Recursos Adicionales

- [LangChain Document Loaders](https://python.langchain.com/docs/modules/data_connection/document_loaders/)
- [LlamaIndex Data Connectors](https://docs.llamaindex.ai/en/stable/module_guides/loading/connector/)
- [Haystack Document Stores](https://docs.haystack.deepset.ai/docs/document_store)

---

**Recomendación Final**: Usa **JSONL** con metadatos ricos para máxima eficiencia y compatibilidad con sistemas RAG.