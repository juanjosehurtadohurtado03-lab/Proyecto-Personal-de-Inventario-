import os
import pytest
from dotenv import load_dotenv
from practice.Project_practice.app.database.connect import get_cursor
from practice.Project_practice.app.database.models import create_tables
from practice.Project_practice.app.service.services import auditar, registrar_venta, Sale, Sale_details
load_dotenv()
TEST_DB = os.getenv("TEST_DB_NAME")

@pytest.fixture(scope="session", autouse=True)
def setub_tables():
    with get_cursor(dbname=TEST_DB) as cursor:
        create_tables(cursor)

@pytest.fixture
def cursor():
    with get_cursor(dbname=TEST_DB) as cur:
        try:
            yield cur
        finally:
            cur.connection.rollback()
            cur.execute("TRUNCATE TABLE products, stock_movements, sales, sale_details "
                        "RESTART IDENTITY CASCADE;")
            cur.connection.commit()

@pytest.fixture
def data_test_product():
    return [('ALI-001', 'Harina de Maíz Precocida 1kg', 'Harina blanca sin gluten', 'Alimentos', 'Paquete', 120, 'P2-E3'), 
            ('ALI-002', 'Arroz Blanco Tipo I 1kg', 'Arroz grano entero', 'Alimentos', 'Paquete', 180, 'P3-E1'), 
            ('ALI-003', 'Aceite Vegetal 1L', 'Aceite comestible refinado', 'Alimentos', 'Botella', 450, 'P4-E3'), 
            ('BEB-001', 'Agua Mineral 1.5L', 'Agua potable sin gas', 'Bebidas', 'Botella', 90, 'P5-N1'), 
            ('LIM-001', 'Detergente en Polvo 500g', 'Detergente multiuso aroma limón', 'Limpieza', 'Bolsa', 250, 'P6-E6')]

@pytest.fixture
def data_test_movements():
    return [(0, 1, 'Inventario inicial', 40, 'COMPRA-001'), 
            (0, 2, 'Inventario inicial', 30, 'COMPRA-001'),
            (0, 3, 'Inventario inicial', 20, 'COMPRA-001'),
            (0, 4, 'Inventario inicial', 50, 'COMPRA-002'),
            (0, 5, 'Inventario inicial', 25, 'COMPRA-002')]

def test_insert_product(cursor):
    cursor.execute("INSERT INTO products (sku, name, description, categoria, unidad_medida, price, ubicacion) VALUES (%s, %s, %s, %s, %s, %s, %s)", ("ZAP-DEP-AZU-42", "Zapatos", "Zapatos Adidas Deportivos Azules Talla 42", "Ropa", "Par", 2000, "P2-E4-N3"))
    cursor.execute("SELECT sku, description, price FROM products WHERE is_active = TRUE")
    result = cursor.fetchone()
    
    assert result is not None
    assert result == ("ZAP-DEP-AZU-42", "Zapatos Adidas Deportivos Azules Talla 42", 2000)

def test_insert_movements(cursor):
    cursor.execute("INSERT INTO products (sku, name, description, categoria, unidad_medida, price, ubicacion) VALUES (%s, %s, %s, %s, %s, %s, %s)", ("ZAP-DEP-AZU-42", "Zapatos", "Zapatos Adidas Deportivos Azules Talla 42", "Ropa", "Par", 2000, "P2-E4-N3"))
    cursor.execute("INSERT INTO products (sku, name, description, categoria, unidad_medida, price, ubicacion) VALUES (%s, %s, %s, %s, %s, %s, %s)", ('CAM-FOR-ROJ-34', 'Camisa Roja Apolo', 'Camisa Formal Roja Apolo Talla 34', 'Ropa', 'Prenda', 5000, 'P6-E6-N1'))
    
    cursor.execute("INSERT INTO stock_movements (num_caja, product_id, motivo, delta_stock, ref) VALUES (%s, %s, %s, %s, %s)", (0, 1, "Compra", 50, "COM-1234"))
    cursor.execute("INSERT INTO stock_movements (num_caja, product_id, motivo, delta_stock, ref) VALUES (%s, %s, %s, %s, %s)", (1, 1, "Venta", -30, "REF-1324"))
    cursor.execute("INSERT INTO stock_movements (num_caja, product_id, motivo, delta_stock, ref) VALUES (%s, %s, %s, %s, %s)", (0, 2, "Compra", 10, "COM-0987"))
    
    stock = auditar(cursor)
    print(repr(stock))
    assert stock is not None
    assert stock[0][0] == 1 and stock[0][1] == "ZAP-DEP-AZU-42" and stock[0][2] == 20
    assert stock[1][0] == 2 and stock[1][1] == "CAM-FOR-ROJ-34" and stock[1][2] == 10

def test_sale_register(cursor, data_test_product, data_test_movements):
    for p in data_test_product:
        cursor.execute("INSERT INTO products (sku, name, description, categoria, unidad_medida, price, ubicacion) VALUES (%s, %s, %s, %s, %s, %s, %s)", (p[0], p[1], p[2], p[3], p[4], p[5], p[6]))
    
    for m in data_test_movements:
        cursor.execute("INSERT INTO stock_movements (num_caja, product_id, motivo, delta_stock, ref) VALUES (%s, %s, %s, %s, %s)", (m[0], m[1], m[2], m[3], m[4]))
    
    sale = Sale(1, 'Efectivo', 'Completada', 'REF-1234')
    sale_details = [Sale_details(1, 1, 'ALT-001', 2), Sale_details(1, 4, 'BEB-001', 3)]
    
    registrar_venta(cursor, sale, sale_details)
    cursor.execute("SELECT id, num_caja, total, pay_method, state FROM sales")
    result = cursor.fetchone()
    print(repr(result))
    assert result[0] == 1 and result[1] == 1 and result[2] == 510 and result[3] == 'Efectivo'
    cursor.execute("EXPLAIN ANALYZE SELECT id, num_caja, total, pay_method, state FROM sales")
    for process in cursor.fetchall():
        print(repr(process))