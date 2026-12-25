from sqlalchemy import select, func, Row
from sqlalchemy.orm import Session
from app.database.models import (Product, Stock_Movement)

class ProductRepository:
    def __init__(self, session: Session) -> None:
        self.session = session
    
    def stock_actual(self, product_id: int | None = None) -> list[Row] | Row | None:
        stmt = (select(Product.id, 
                    Product.sku, 
                    func.coalesce(func.sum(Stock_Movement.delta_stock), 0).label("total_stock"))
                .outerjoin(Stock_Movement, Product.id == Stock_Movement.product_id)
                .group_by(Product.id, Product.sku)
                .order_by(Product.id.asc())
                )
        if product_id is not None:
            stmt = stmt.where(Product.id == product_id)
            return self.session.execute(stmt).first()
        return list(self.session.execute(stmt).all())

    def search_product_by_id(self, product_id: int) -> "Product" | None:
        stmt = (select(Product).where(Product.id == product_id).with_for_update())
        return self.session.scalar(stmt)
