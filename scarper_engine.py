import requests
from bs4 import BeautifulSoup
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models
import re



def clean_currency(price_str):
    #"Convierte RD$ 1,200,000 o US$25,000 a número flotante"

    if not price_str:
        return None
    #Extraer solo los números
    numeric_price = re.sub(r'[^\d.]', '', price_str.replace(',' ''))

    try:
        price = float(numeric_price)
        # Si detecta que es dolares (tasa fija de prueba 58.5)
        if "US" in price_str.upper() or "$" in price_str and price < 100000:
            price = price * 58.5 #Aqui usare una api de tasa de cambio
        return price
    except:
        return None

def scrape_example_page(model_id, year):
    db = SessionLocal()
    #Url de ejemplo (esto varía según el portal que elijas)
    #Por ahora simularemos la extracción de datos
    print(f"Buscando datos para Modelo ID: {model_id}, Año: {year}...")

    #SIMULACIÓN de lo que encontraría el scraper en el HTML:
    mock_data = [
        {"price": "RD$ 950,000", "url": "anuncio1.com"},
        {"price": "US$ 17,500", "price": "anuncio2.com"},
        {"price": "RD$ 1,050,000", "price": "anuncio3.com"},
    ]

    for item in mock_data:
        final_prince = clean_currency(item['price'])
        if final_prince:
            new_entry = models.MarketData(
                model_id = model_id,
                year = year,
                price = final_prince,
                source_url = item['url']
            )
            db.add(new_entry)

    db.commit()
    db.close()
    print("Done!")

if __name__ == "__main__":
    scrape_example_page(1, 2018)
