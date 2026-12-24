from app.database.models import Product

def test_insert_movements(session_repo, session_services, data_test_product, data_test_movements):
    session_repo.add_all(data_test_product)
    session_repo.flush()
    
    session_repo.add_all(data_test_movements)
    session_repo.commit()
    
    stock = session_services.auditar()
    print(repr(stock))
    assert isinstance(stock, list)
    assert len(stock) == len(data_test_product)
    assert stock[0].id == data_test_product[0].id
    assert stock[0].sku == data_test_product[0].sku
    assert stock[0].total_stock >= 0

# def test_sale_register(cursor, data_test_product, data_test_movements):
#     for p in data_test_product:
#         cursor.execute("INSERT INTO products (sku, name, description, categoria, unidad_medida, price, ubicacion) VALUES (%s, %s, %s, %s, %s, %s, %s)", (p[0], p[1], p[2], p[3], p[4], p[5], p[6]))
    
#     for m in data_test_movements:
#         cursor.execute("INSERT INTO stock_movements (num_caja, product_id, motivo, delta_stock, ref) VALUES (%s, %s, %s, %s, %s)", (m[0], m[1], m[2], m[3], m[4]))
    
#     sale = Sale(1, 'Efectivo', 'Completada', 'REF-1234')
#     sale_details = [Sale_details(1, 1, 'ALT-001', 2), Sale_details(1, 4, 'BEB-001', 3)]
    
#     registrar_venta(cursor, sale, sale_details)
#     cursor.execute("SELECT id, num_caja, total, pay_method, state FROM sales")
#     result = cursor.fetchone()
#     print(repr(result))
#     assert result[0] == 1 and result[1] == 1 and result[2] == 510 and result[3] == 'Efectivo'
#     cursor.execute("EXPLAIN ANALYZE SELECT id, num_caja, total, pay_method, state FROM sales")
#     for process in cursor.fetchall():
#         print(repr(process))