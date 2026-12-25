from datetime import datetime
from sqlalchemy import CheckConstraint, String, Integer, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .sale_details import Sale_Detail
class Sale(Base):
    __tablename__ = "sale"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    num_caja: Mapped[int] = mapped_column(Integer, nullable=False)
    fecha_movimiento: Mapped[datetime] = mapped_column(DateTime(timezone=True), 
                                                    server_default=func.now(), 
                                                    nullable=False,
                                                    index=True)
    total: Mapped[int] = mapped_column(Integer, nullable=False)
    metodo_pago: Mapped[str] = mapped_column(String(15), nullable=False)
    ref: Mapped[str] = mapped_column(String(15), nullable=False, index=True)
    estado: Mapped[str] = mapped_column(String(15), nullable=False)
    sale_details: Mapped[list["Sale_Detail"]] = relationship(back_populates="sale")
    
    __table_args__ = (
        CheckConstraint("total > 0", name="the_total_not_cero"),
    )