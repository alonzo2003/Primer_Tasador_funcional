# AQUÍ va el algoritmo de cálculo (Min/Max/Avg)

from sqlalchemy.orm import Session
from app import models
import statistics

def calculate_market_value(db: Session, model_id: int, year: int):
    # 1. Buscar todos los precios en la DB para ese modelo y año
    prices_query = db.query(models.MarketData.price).filter(
        models.MarketData.model_id == model_id,
                 models.MarketData.year == year
    ).all()

    #Convertir lista de tuplas a listas de números
    price_list = [float(p[0]) for p in prices_query]

    if len(price_list) < 3:
        return {
            "status": "insufficient_data",
            "message": "a'un no hay suficientes veh'iculos similares para dar un precio exacto."
        }

    #2. Limpieza de datos (Quitar el 10% mas alto y e; 10% mas bajo)
    price_list.sort()
    cutoff = max(1,int(len(price_list) * 0.1))
    clean_prices = price_list[cutoff:-cutoff] if len(price_list) > 5 else price_list

    #3. Calculos estadisticos
    avg_price = statistics.mean(clean_prices)
    min_price = min(clean_prices)
    max_price = max(clean_prices)

    return {
        "status": "success",
        "current": "DOP",
        "results": {
            "min": round(min_price, 2),
            "max": round(max_price, 2),
            "avg": round(avg_price, 2),
            "sample_size": len(price_list)
        }
    }



