from app.database import SessionLocal, engine
from app import models


db = SessionLocal()

def seed_data():
    print("Iniciando carga de datos para RD")

    #1. Definimos las marcas y sus modelos populares
    data = {
        "Toyota": ["Corolla","Hilux", "Rav4", "4Runner", "Land Cruiser"],
        "Honda": ["Civic", "CR-V", "Accord", "Fit"],
        "Hyundai": ["Santa Fe", "Tucson", "Sonata", "Elantra", "Kona"],
        "Kia": ["Sorento", "Sportage", "K5", "Picanto"],
        "Ford": ["Explorer", "F-150", "Escape"]
    }

    for brand_name, models_list in data.items():
        # Verificamos si la marca ya existe
        db_brand = db.query(models.Brand).filter(models.Brand.name == brand_name).first()
        if not db_brand:
            db_brand = models.Brand(name=brand_name)
            db.add(db_brand)
            db.commit()
            db.refresh(db_brand)
            print(f"✅ Marca añadida: {brand_name}")

        for model_name in models_list:
            # Verificamos si el modelo ya existe para esa marca
            db_model = db.query(models.Model).filter(
                models.Model.name == model_name,
                models.Model.brand_id == db_brand.id
            ).first()

            if not db_model:
                new_model = models.Model(name=model_name, brand_id=db_brand.id)
                db.add(new_model)
                print(f"   + Modelo añadido: {model_name}")

    db.commit()
    print("\n¡Listo! Base de datos poblada correctamente.")


if __name__ == "__main__":
    seed_data()
    db.close()