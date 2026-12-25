from app.service.services import ProductService, SaleSchema, SaleDetailsSchema
from app.database.db import engine, SessionLocal
from app.database.models.base import Base

sale = SaleSchema(1, 'Efectivo', 'Completada', 'REF-1234')
sale_details = [SaleDetailsSchema(1, 1, 'ALI-001', 2), SaleDetailsSchema(1, 4, 'BEB-001', 3)]

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    
    service = ProductService(SessionLocal)
    
    stock_list = service.auditar()
    
    service.registrar_venta(sale, sale_details)
    
    if not stock_list:
        print("Ningun producto tiene movimiento todavia.")
    else:
        for stock in stock_list:
            print(f"{stock[0]}: {stock[1]}")