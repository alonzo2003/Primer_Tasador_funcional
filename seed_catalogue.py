from app.database import SessionLocal
from app import models

def seed_data():
    db = SessionLocal()

    #Diccionario de Marcas y Modelos mas comunes en RD
    catalogue = {
        "Toyota": ["Corolla", "Camry", "RAV4", "Hilux", "Land Cruiser", "4Runner", "Tacoma"],
        "Honda": ["Civic", "Accord", "CR-V", "Fit", "Pilot"],
        "Hyundai": ["Santa Fe", "Tucson", "Sonata", "Elantra", "Accent", "Kona"],
        "Kia": ["Sportage", "Sorento", "K5", "Picanto", "Rio"],
        "Mazda": ["CX-5", "CX-9", "Mazda 3", "Mazda 6"],
        "Nissan": ["Frontier", "X-Trail", "Sentra", "Note", "Kicks"],
        "Chevrolet": ["Tahoe", "Suburban", "Colorado", "Equinox"],
        "Ford": ["F-150", "Explorer", "Escape", "Focus"],
        "BMW": ["X5", "X3", "Serie 3", "Serie 5"],
        "Mercedes-Benz": ["GLE", "Clase C", "Clase E", "GLC"]
    }

    for brand_name, models_list in catalogue.items():
        # Crear o buscar la marca

        brand = db.query(models.Brand).filter_by(name=brand_name).first()
        if not brand:
            brand = models.Brand(name=brand_name)
            db.add(brand)
            db.commit()
            db.refresh(brand)

        for m_name in models_list:
            exists = db.query(models.Model).filter(
                models.Model.name == m_name,
                models.Model.Brand_id == brand.id
            ).first()

            if not exists:
                new_model = models.Model(name=m_name, brand_id=brand.id)
                db.add(new_model)

    db.commit()
    db.close()
    print("Catalogo cargado con exito.")

if __name__ == "__main__":
    seed_data()






