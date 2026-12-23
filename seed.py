import psycopg
from practice.Project_practice.app.database.connect import get_cursor
from practice.Project_practice.app.database.models import create_tables

products = [('ALI-001', 'Harina de Maíz Precocida 1kg', 'Harina blanca sin gluten', 'Alimentos', 'Paquete', 120, 'P2-E3'), 
            ('ALI-002', 'Arroz Blanco Tipo I 1kg', 'Arroz grano entero', 'Alimentos', 'Paquete', 180, 'P3-E1'), 
            ('ALI-003', 'Aceite Vegetal 1L', 'Aceite comestible refinado', 'Alimentos', 'Botella', 450, 'P4-E3'), 
            ('BEB-001', 'Agua Mineral 1.5L', 'Agua potable sin gas', 'Bebidas', 'Botella', 90, 'P5-N1'), 
            ('LIM-001', 'Detergente en Polvo 500g', 'Detergente multiuso aroma limón', 'Limpieza', 'Bolsa', 250, 'P6-E6')]

movements = [(0, 1, 'Inventario inicial', 40, 'COMPRA-001'), 
            (0, 2, 'Inventario inicial', 30, 'COMPRA-001'),
            (0, 3, 'Inventario inicial', 20, 'COMPRA-001'),
            (0, 4, 'Inventario inicial', 50, 'COMPRA-002'),
            (0, 5, 'Inventario inicial', 25, 'COMPRA-002')]

# sale = [(1, '2026-12-14 09:15:00', 510, 'efectivo', 'Completada'), 
#     (2, '2026-12-14 11:40:00', 1130, 'pago_movil', 'Completada'), 
#     (1, '2026-12-14 15:05:00', 450, 'tarjeta', 'Anulada')]

# sale_details = [(1, 1, 'ALI-001', 2, 120, 240),
#     (1, 4, 'BEB-001', 3, 90, 270),
#     (2, 2, 'ALI-002', 1, 180, 180),
#     (2, 3, 'ALI-003', 1, 450, 450),
#     (2, 5, 'LIM-001', 2, 250, 500),
#     (3, 4, 'BEB-001', 5, 90, 450)]

with get_cursor() as cursor:
    create_tables(cursor)
    for p in products:
        cursor.execute("INSERT INTO products (sku, name, description, categoria, unidad_medida, price, ubicacion) VALUES (%s, %s, %s, %s, %s, %s, %s) ON CONFLICT (sku) DO NOTHING", (p[0], p[1], p[2], p[3], p[4], p[5], p[6]))
    
    for m in movements:
        cursor.execute("INSERT INTO stock_movements (num_caja, product_id, motivo, delta_stock, ref) VALUES (%s, %s, %s, %s, %s)", (m[0], m[1], m[2], m[3], m[4]))