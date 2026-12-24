from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database.models import Product

def test_insert_product(session_repo: Session, data_test_product: list[Product]):
    session_repo.add_all(data_test_product)
    session_repo.commit()
    stmt = (select(Product).order_by(Product.id.asc()))
    result = session_repo.scalars(stmt).all()
    
    assert len(result) == len(data_test_product)
    for esperado, recibido in zip(data_test_product, result):
        assert recibido.id is not None
        assert recibido.sku == esperado.sku
        assert recibido.name == esperado.name