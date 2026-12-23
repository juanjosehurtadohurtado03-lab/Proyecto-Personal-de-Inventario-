from sqlalchemy import CheckConstraint, String, Integer, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from models import Base, Product
from datetime import datetime

class Stock_Movement(Base):
    __tablename__ = "stock_movement"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    num_caja: Mapped[int] = mapped_column(Integer, nullable=False)
    motivo: Mapped[str] = mapped_column(String(20), nullable=False)
    delta_stock: Mapped[int] = mapped_column(Integer, nullable=False)
    ref: Mapped[str] = mapped_column(String(15), nullable=False, index=True)
    fecha_movimiento: Mapped[datetime] = mapped_column(DateTime(timezone=True), 
                                                    server_default=func.now(), 
                                                    nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey("product.id", ondelete="RESTRICT"),
                                            nullable=False,
                                            index=True)
    product: Mapped["Product"] = relationship(back_populates="movimiento")
    
    __table_args__ = (
        CheckConstraint("delta_stock != 0", name="movement_not_cero")
    )