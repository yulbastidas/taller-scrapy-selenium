import scrapy
from scrapy_playwright.page import PageCoroutine

class PopulationSpider(scrapy.Spider):
    name = "population"
    allowed_domains = ["worldometers.info"]
    start_urls = ["https://www.worldometers.info/world-population/"]

    async def parse(self, response):
        # Abrir con playwright (para que cargue JS)
        page = response.meta["playwright_page"]

        # Esperar a que aparezca la tabla
        await page.wait_for_selector("table#example2")

        # Extraer HTML renderizado
        content = await page.content()
        response = scrapy.Selector(text=content)

        rows = response.css("table#example2 tbody tr")

        if not rows:
            self.logger.error("❌ No se encontraron filas en la tabla, incluso con Playwright.")
        
        for row in rows:
            yield {
                "Rank": row.css("td:nth-child(1)::text").get(),
                "Country": row.css("td:nth-child(2) a::text").get(),
                "Population": row.css("td:nth-child(3)::text").get(),
                "World %": row.css("td:nth-child(4)::text").get(),
                "Land Area": row.css("td:nth-child(5)::text").get(),
                "Density": row.css("td:nth-child(6)::text").get(),
                "Growth Rate": row.css("td:nth-child(7)::text").get(),
            }

        await page.close()
