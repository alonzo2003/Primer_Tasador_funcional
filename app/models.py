# Definición de Tablas (Brands, Models, Pricing)

from sqlalchemy import Column, Integer, String, ForeignKey, Numeric, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base

class Brand(Base):
    __tablename__ = "brands"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)
    logo_url = Column(Text, nullable=True)

    # Relación: Una marca tiene muchos modelos
    models = relationship("Model", back_populates="brand", cascade="all, delete-orphan")

class Model(Base):
    __tablename__ = "models"

    id = Column(Integer, primary_key=True, index=True)
    brand_id = Column(Integer, ForeignKey("brands.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(100), nullable=False)

    # Relaciones
    brand = relationship("Brand", back_populates="models")
    prices = relationship("MarketData", back_populates="model", cascade="all, delete-orphan")

class MarketData(Base):
    __tablename__ = "market_data"

    id = Column(Integer, primary_key=True, index=True)
    model_id = Column(Integer, ForeignKey("models.id", ondelete="CASCADE"), nullable=False)
    year = Column(Integer, nullable=False)
    price = Column(Numeric(12, 2), nullable=False)
    mileage = Column(Integer, nullable=True)
    source_url = Column(Text, nullable=False)
    data_scraped = Column(DateTime(timezone=True), server_default=func.now())

    # Relación de vuelta al modelo
    model = relationship("Model", back_populates="prices")