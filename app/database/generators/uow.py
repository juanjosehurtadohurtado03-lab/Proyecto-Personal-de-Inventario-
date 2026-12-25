from sqlalchemy.orm import Session, sessionmaker
from app.database.repositories import (ProductRepository, StockMovementRepository, SaleRepository, SaleDetailRepository)

class UnitOfWork:
    def __init__(self, session_factory: sessionmaker[Session]):
        self.session_factory = session_factory
    
    def __enter__(self) -> "UnitOfWork":
        self.session = self.session_factory()
        self.product_repo = ProductRepository(self.session)
        self.stock_movement_repo = StockMovementRepository(self.session)
        self.sale_repo = SaleRepository(self.session)
        self.sale_detail_repo = SaleDetailRepository(self.session)
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        try:
            if exc_type is not None:
                self.session.rollback()
        finally:
            self.session.close()
    
    def commit(self) -> None:
        self.session.commit()
    
    def rollback(self) -> None:
        self.session.rollback()