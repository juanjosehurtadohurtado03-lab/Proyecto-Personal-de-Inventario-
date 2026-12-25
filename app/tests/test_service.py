from sqlalchemy import select, func
from app.database.models import Sale, Sale_Detail, Stock_Movement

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

def test_sale_register(session_repo, session_services, data_test_product, data_test_movements, data_test_sale_and_details, data_test_sale_and_details_schema):
    session_repo.add_all(data_test_product)
    session_repo.flush()
    
    session_repo.add_all(data_test_movements)
    session_repo.commit()
    
    session_services.crear_venta(data_test_sale_and_details_schema[0], data_test_sale_and_details_schema[1])
    
    stmt_sale = (select(Sale))
    result_sale = session_repo.scalar(stmt_sale)
    
    stmt_detail = (select(Sale_Detail))
    result_detail = session_repo.scalars(stmt_detail).all()
    
    stmt_detail_group = (select(Sale_Detail.sale_id,
                            func.coalesce(func.sum(Sale_Detail.subtotal), 0).label("total"))
                        .group_by(Sale_Detail.sale_id)
                        .order_by(Sale_Detail.sale_id.asc()))
    result_detail_group = session_repo.execute(stmt_detail_group).all()
    
    stmt_movement = (select(Stock_Movement)
                    .where(Stock_Movement.sale_id == result_sale.id))
    result_movement = session_repo.scalars(stmt_movement).all()
    
    assert result_sale is not None
    assert len(data_test_sale_and_details_schema[1]) == len(result_detail)
    assert result_sale.total == result_detail_group[0].total
    for d in result_detail:
        assert result_sale.id == d.sale_id
    assert len(result_movement) > 0 