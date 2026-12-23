from practice.Project_practice.app.service.services import auditar, registrar_venta, Sale, Sale_details
from app.database.db import engine
from app.database.models import Base

sale = Sale(1, 'Efectivo', 'Completada', 'REF-1234')
sale_details = [Sale_details(1, 1, 'ALT-001', 2), Sale_details(1, 4, 'BEB-001', 3)]

# if __name__ == "__main__":
#     Base.metadata.create_all(engine)
        
        
        
#         stock_list = auditar(cursor)
#         registrar_venta(cursor, sale, sale_details)
    
#     if not stock_list:
#         print("Ningun producto tiene movimiento todavia.")
#     else:
#         for stock in stock_list:
#             print(f"{stock[0]}: {stock[1]}")