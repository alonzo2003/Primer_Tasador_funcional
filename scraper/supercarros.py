import requests
from bs4 import BeautifulSoup
import time
import random
from app.database import SessionLocal
from app import models
import re

# Simulamos ser un navegador real para evitar bloqueos
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
}


def get_supercarros_data(brand_name, model_name, year, model_id):
    # Formateamos la URL (minúsculas y sin espacios)
    url = f"https://www.supercarros.com/carros/{brand_name.lower()}/{model_name.lower().replace(' ', '-')}/{year}/"

    print(f"🕵️ Explorando: {url}")

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code != 200:
            print(f"❌ Error {response.status_code} al acceder a la página.")
            return

        soup = BeautifulSoup(response.text, 'html.parser')
        db = SessionLocal()

        # En SuperCarros, los anuncios suelen estar en elementos con clase 'item' o 'card'
        # Buscamos los contenedores de precio (esto puede variar si cambian el diseño)
        listings = soup.find_all('div', class_='price')

        count = 0
        for list_item in listings:
            price_text = list_item.get_text(strip=True)

            # Limpiamos el precio usando nuestra lógica anterior
            # (Asumimos que clean_currency está disponible o la pegamos aquí)
            numeric_price = re.sub(r'[^\d]', '', price_text)

            if numeric_price:
                price = float(numeric_price)

                # Conversión simple: Si el precio es bajo (ej. < 100,000) asumimos US$
                if "US" in price_text or price < 100000:
                    price = price * 58.5  # Tasa RD$ promedio

                # Guardamos en la base de datos
                new_data = models.MarketData(
                    model_id=model_id,
                    year=year,
                    price=price,
                    source_url=url  # Guardamos la búsqueda como referencia
                )
                db.add(new_data)
                count += 1

        db.commit()
        db.close()
        print(f"✅ Se encontraron y guardaron {count} precios para {brand_name} {model_name} {year}")

    except Exception as e:
        print(f"⚠️ Error en el scraper: {e}")


if __name__ == "__main__":
    # Prueba real: Toyota (ID 1), Corolla (ID 1), Año 2020
    get_supercarros_data("Toyota", "Corolla", 2020, 1)