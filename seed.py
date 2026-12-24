from app.database.models import (Product, Stock_Movement, Sale, Sale_Detail)
from app.database.db import SessionLocal

products = [
    Product(sku='ALI-001', name='Harina de Maíz Precocida 1kg', descripcion='Harina blanca sin gluten', categoria='Alimentos', unidad_medida='Paquete', precio=120, ubicacion='P2-E3'), 
    Product(sku='ALI-002', name='Arroz Blanco Tipo I 1kg', descripcion='Arroz grano entero', categoria='Alimentos', unidad_medida='Paquete', precio=180, ubicacion='P3-E1'), 
    Product(sku='ALI-003', name='Aceite Vegetal 1L', descripcion='Aceite comestible refinado', categoria='Alimentos', unidad_medida='Botella', precio=450, ubicacion='P4-E3'), 
    Product(sku='BEB-001', name='Agua Mineral 1.5L', descripcion='Agua potable sin gas', categoria='Bebidas', unidad_medida='Botella', precio=90, ubicacion='P5-N1'), 
    Product(sku='LIM-001', name='Detergente en Polvo 500g', descripcion='Detergente multiuso aroma limón', categoria='Limpieza', unidad_medida='Bolsa', precio=250, ubicacion='P6-E6')]

movements = [
    Stock_Movement(num_caja=0, motivo='Inventario inicial', delta_stock=40, ref='COMPRA-001', product_id=1), 
    Stock_Movement(num_caja=0, motivo='Inventario inicial', delta_stock=30, ref='COMPRA-001', product_id=2),
    Stock_Movement(num_caja=0, motivo='Inventario inicial', delta_stock=20, ref='COMPRA-001', product_id=3),
    Stock_Movement(num_caja=0, motivo='Inventario inicial', delta_stock=50, ref='COMPRA-002', product_id=4),
    Stock_Movement(num_caja=0, motivo='Inventario inicial', delta_stock=25, ref='COMPRA-002', product_id=5)]

def insert_seed(session):
    with SessionLocal() as session:
        try:
            session.add_all(products)
            session.flush()
            
            session.add_all(movements)
            session.commit()
        finally:
            session.close()