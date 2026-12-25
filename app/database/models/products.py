from sqlalchemy import CheckConstraint, String, Integer, Boolean, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .stock_movements import Stock_Movement
    from .sale_details import Sale_Detail
class Product(Base):
    __tablename__ = "product"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(String(15), nullable=False, unique=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    descripcion: Mapped[str] = mapped_column(String(255))
    categoria: Mapped[str] = mapped_column(String(30), nullable=False)
    unidad_medida: Mapped[str] = mapped_column(String(15), nullable=False)
    precio: Mapped[int] = mapped_column(Integer, nullable=False)
    ubicacion: Mapped[str] = mapped_column(String(15), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, 
                                            default=True, 
                                            server_default=text("true"))
    movimiento: Mapped[list["Stock_Movement"]] = relationship(back_populates="product")
    sale_details: Mapped[list["Sale_Detail"]] = relationship(back_populates="product")
    
    __table_args__ = (
        CheckConstraint("precio > 0", name="check_price_positive"),
    )