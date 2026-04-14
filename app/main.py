# Punto de entrada de FastAPI (Arranca el servidor)

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from . import models, database, schemas, logic

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ruta para obtener todas las Marcas
@app.get("/brands", response_model=List[schemas.BrandSchema])
def get_brands(db: Session = Depends(database.get_db)):
    brands = db.query(models.Brand).all()
    return brands

# Ruta para obtener Modelos de una Marca específica
@app.get("/brands/{brand_id}/models", response_model=List[schemas.ModelSchema])
def get_models_by_brand(brand_id: int, db: Session = Depends(database.get_db)):
    models_list = db.query(models.Model).filter(models.Model.brand_id == brand_id).all()
    if not models_list:
        raise HTTPException(status_code=404, detail="No se encontraron modelos para esta marca")
    return models_list

# Ruta de prueba para el cálculo (Placeholder para el MVP)
@app.get("/estimate")
def get_price_estimate(model_id: int, year: int, db: Session = Depends(database.get_db)):
    result = logic.calculate_market_value(db, model_id, year)

    if result["status"] == "insufficient_data":
        raise HTTPException(status_code=404, detail= result["message"])
    return result