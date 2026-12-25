from sqlalchemy.orm import Session
from app.database.models import Stock_Movement

class StockMovementRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    
    def registrar_movimiento(self, movement: Stock_Movement):
        self.session.add(movement)
        self.session.flush()