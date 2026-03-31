import scrapy


class QuotesSpider(scrapy.Spider):
    """
    Spider para extraer citas (quotes) del sitio web quotes.toscrape.com
    
    Este spider extrae:
    - Texto de la cita
    - Autor de la cita
    - Tags asociados a la cita
    """
    name = "quotes"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]

    def parse(self, response):
        """
        Método principal para parsear la respuesta y extraer datos
        
        Args:
            response: Objeto de respuesta de Scrapy
            
        Yields:
            dict: Diccionario con los datos extraídos de cada cita
        """
        # Extraer todas las citas de la página
        for quote in response.css('div.quote'):
            yield {
                'text': quote.css('span.text::text').get(),
                'author': quote.css('small.author::text').get(),
                'tags': quote.css('div.tags a.tag::text').getall(),
            }

        # Seguir el enlace a la siguiente página si existe
        next_page = response.css('li.next a::attr(href)').get()
        if next_page is not None:
            yield response.follow(next_page, self.parse)

# Made with Bob
