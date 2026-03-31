import scrapy
from datetime import datetime
import hashlib


class QuotesRagSpider(scrapy.Spider):
    """
    Spider optimizado para casos de uso RAG (Retrieval-Augmented Generation)
    
    Este spider extrae citas y las estructura de manera óptima para:
    - Vector databases (Pinecone, Weaviate, Chroma, etc.)
    - RAG frameworks (LangChain, LlamaIndex, Haystack)
    - Sistemas de búsqueda semántica
    
    Características:
    - Exporta en formato JSONL (JSON Lines)
    - Incluye metadatos ricos para filtrado
    - Genera IDs únicos para deduplicación
    - Proporciona contenido enriquecido con contexto
    """
    name = "quotes_rag"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]
    
    # Configuración personalizada para exportación JSONL
    custom_settings = {
        'FEEDS': {
            'output/quotes_rag.jsonl': {
                'format': 'jsonlines',
                'encoding': 'utf-8',
                'overwrite': True,
                'indent': None,  # Sin indentación para JSONL
            },
        },
        # Configuración para rastreo responsable
        'DOWNLOAD_DELAY': 1,
        'CONCURRENT_REQUESTS_PER_DOMAIN': 1,
        'ROBOTSTXT_OBEY': True,
    }

    def parse(self, response):
        """
        Extrae citas y las estructura para RAG
        
        Args:
            response: Objeto de respuesta de Scrapy
            
        Yields:
            dict: Documento estructurado para RAG con:
                - id: Identificador único
                - content: Texto principal para embedding
                - metadata: Metadatos para filtrado y contexto
                - enriched_content: Texto enriquecido con contexto adicional
        """
        for quote in response.css('div.quote'):
            # Extraer datos básicos
            text = quote.css('span.text::text').get()
            author = quote.css('small.author::text').get()
            tags = quote.css('div.tags a.tag::text').getall()
            
            # Limpiar texto (remover comillas decorativas)
            if text:
                text = text.strip('"').strip('"').strip()
            
            # Generar ID único basado en el contenido
            doc_id = self._generate_id(text)
            
            # Crear documento optimizado para RAG
            yield {
                # ID único para deduplicación
                'id': doc_id,
                
                # Contenido principal (usado para crear embeddings)
                'content': text,
                
                # Metadatos estructurados (para filtrado y contexto)
                'metadata': {
                    'author': author,
                    'tags': tags,
                    'source': 'quotes.toscrape.com',
                    'source_url': response.url,
                    'scraped_at': datetime.now().isoformat(),
                    'doc_type': 'quote',
                    'language': 'en',
                    'num_tags': len(tags),
                    'has_author': bool(author),
                },
                
                # Contenido enriquecido con contexto (opcional, mejora la recuperación)
                'enriched_content': self._enrich_content(text, author, tags),
                
                # Versión del documento (útil para actualizaciones)
                'version': '1.0',
            }
        
        # Seguir el enlace a la siguiente página si existe
        next_page = response.css('li.next a::attr(href)').get()
        if next_page is not None:
            yield response.follow(next_page, self.parse)
    
    def _generate_id(self, text):
        """
        Genera un ID único basado en el contenido
        
        Args:
            text: Texto de la cita
            
        Returns:
            str: Hash MD5 del texto
        """
        if not text:
            return hashlib.md5(str(datetime.now()).encode()).hexdigest()
        return hashlib.md5(text.encode('utf-8')).hexdigest()
    
    def _enrich_content(self, text, author, tags):
        """
        Enriquece el contenido con contexto adicional
        
        Esto mejora la calidad de la recuperación en sistemas RAG
        al proporcionar más contexto semántico.
        
        Args:
            text: Texto de la cita
            author: Autor de la cita
            tags: Lista de tags
            
        Returns:
            str: Contenido enriquecido
        """
        parts = []
        
        # Agregar autor si existe
        if author:
            parts.append(f"Quote by {author}")
        
        # Agregar el texto principal
        if text:
            parts.append(text)
        
        # Agregar tags si existen
        if tags:
            tags_str = ", ".join(tags)
            parts.append(f"Topics: {tags_str}")
        
        return ". ".join(parts)

# Made with Bob
