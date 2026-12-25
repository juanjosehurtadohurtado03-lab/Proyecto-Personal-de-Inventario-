from sqlalchemy import CheckConstraint, Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .products import Product
    from .sales import Sale
class Sale_Detail(Base):
    __tablename__ = "sale_detail"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(String(15), nullable=False)
    cant: Mapped[int] = mapped_column(Integer, nullable=False)
    precio_uni: Mapped[int] = mapped_column(Integer, nullable=False)
    subtotal: Mapped[int] = mapped_column(Integer, nullable=False)
    sale_id: Mapped[int] = mapped_column(ForeignKey("sale.id", ondelete="RESTRICT"), 
                                            nullable=False,
                                            index=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("product.id", ondelete="RESTRICT"), 
                                            nullable=False,
                                            index=True)
    product: Mapped["Product"] = relationship(back_populates="sale_details")
    sale: Mapped["Sale"] = relationship(back_populates="sale_details")
    
    __table_args__ = (
        CheckConstraint("cant > 0", name="cant_is_not_cero_or_minor"),
        CheckConstraint("subtotal > 0", name="the_subtotal_not_cero_or_minor"),
        CheckConstraint("precio_uni > 0", name="the_price_uni_not_cero_or_minor")
    )