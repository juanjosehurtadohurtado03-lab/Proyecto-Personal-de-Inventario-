from sqlalchemy.orm import Session
from app.database.models import Sale

class SaleRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    
    def registrar_venta(self, sale: Sale):
        self.session.add(sale)
        self.session.flush()
        return sale.id