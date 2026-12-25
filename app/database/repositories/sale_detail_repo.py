from sqlalchemy.orm import Session
from app.database.models import Sale_Detail

class SaleDetailRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    
    def registrar_detalles_de_venta(self, sale_detail: Sale_Detail):
        self.session.add(sale_detail)
        self.session.flush()
