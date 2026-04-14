# Reglas de qué datos entran y salen (Pydantic)

from pydantic import BaseModel
from typing import List, Optional

# Esquema para Modelos
class ModelSchema(BaseModel):
    id: int
    name: str
    brand_id: int

    class Config:
        from_attributes = True

# Esquema para Marcas
class BrandSchema(BaseModel):
    id: int
    name: str
    logo_url: Optional[str] = None

    class Config:
        from_attributes = True
