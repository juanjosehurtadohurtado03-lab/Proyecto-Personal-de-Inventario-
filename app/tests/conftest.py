import pytest
from app.config import TEST_DATABASE_URL
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.database.models.base import Base
from app.database.models import Product, Stock_Movement, Sale, Sale_Detail
from app.service.services import ProductService, SaleSchema, SaleDetailsSchema

engine = create_engine(TEST_DATABASE_URL, echo=True)
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)

@pytest.fixture(scope="session", autouse=True)
def init_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def session_repo():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.rollback()
        session.execute(text("TRUNCATE TABLE product, stock_movement, sale, sale_detail RESTART IDENTITY CASCADE"))
        session.commit()
        session.close()

@pytest.fixture
def session_services():
    return ProductService(SessionLocal)

@pytest.fixture
def data_test_product():
    return [
        Product(sku='ALI-001', name='Harina de Maíz Precocida 1kg', descripcion='Harina blanca sin gluten', categoria='Alimentos', unidad_medida='Paquete', precio=120, ubicacion='P2-E3'), 
        Product(sku='ALI-002', name='Arroz Blanco Tipo I 1kg', descripcion='Arroz grano entero', categoria='Alimentos', unidad_medida='Paquete', precio=180, ubicacion='P3-E1'), 
        Product(sku='ALI-003', name='Aceite Vegetal 1L', descripcion='Aceite comestible refinado', categoria='Alimentos', unidad_medida='Botella', precio=450, ubicacion='P4-E3'), 
        Product(sku='BEB-001', name='Agua Mineral 1.5L', descripcion='Agua potable sin gas', categoria='Bebidas', unidad_medida='Botella', precio=90, ubicacion='P5-N1'), 
        Product(sku='LIM-001', name='Detergente en Polvo 500g', descripcion='Detergente multiuso aroma limón', categoria='Limpieza', unidad_medida='Bolsa', precio=250, ubicacion='P6-E6')]

@pytest.fixture
def data_test_movements():
    return [
        Stock_Movement(num_caja=0, motivo='Inventario inicial', delta_stock=40, ref='COMPRA-001', product_id=1), 
        Stock_Movement(num_caja=0, motivo='Inventario inicial', delta_stock=30, ref='COMPRA-001', product_id=2),
        Stock_Movement(num_caja=0, motivo='Inventario inicial', delta_stock=20, ref='COMPRA-001', product_id=3),
        Stock_Movement(num_caja=0, motivo='Inventario inicial', delta_stock=50, ref='COMPRA-002', product_id=4),
        Stock_Movement(num_caja=0, motivo='Inventario inicial', delta_stock=25, ref='COMPRA-002', product_id=5)]

@pytest.fixture
def data_test_sale_and_details():
            return [Sale(num_caja=1,
                total=510,
                metodo_pago='Efectivo',
                estado='Completada',
                ref='REF-1234',
                sale_details=[
                Sale_Detail(product_id=1, sku='ALI-001', cant=2, precio_uni=120, subtotal=240), 
                Sale_Detail(product_id=4, sku='BEB-001', cant=3, precio_uni=90, subtotal=270)]
                        )
                    ]

@pytest.fixture
def data_test_sale_and_details_schema():
    sale = SaleSchema(num_caja=2, metodo_pago="Tarjeta", estado="Completado", ref="REF-9754")
    
    details = [SaleDetailsSchema(product_id=2, sku="ALI-002", cant=5),
            SaleDetailsSchema(product_id=1, sku="ALI-001", cant=3)
            ]
    
    return [sale, details]