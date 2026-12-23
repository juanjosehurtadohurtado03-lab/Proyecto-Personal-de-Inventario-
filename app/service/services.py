from sqlalchemy.orm import Session, sessionmaker
from app.database.generators.uow import UnitOfWork
from app.database.models import Product, Stock_Movement, Sale, Sale_Detail
from dataclasses import dataclass

@dataclass(frozen=True)
class SaleSchema:
    num_caja: int
    pay_method: str
    state: str
    ref: str

@dataclass
class SaleDetailsSchema:
    product_id: int
    sku: str
    cant: int

class ProductService:
    def __init__(self, session_factory: sessionmaker[Session]):
        self.session_factory = session_factory
    
    def auditar(self) -> list:
        with UnitOfWork(self.session_factory) as uow:
            stock = uow.product_repo.stock_actual()
            if not stock:
                return []
            return stock

    def registrar_venta(self, sale: SaleSchema, sale_details: list[SaleDetailsSchema]):
        with UnitOfWork(self.session_factory) as uow:
            total = 0
            productos_validados = {}
            for detail in sale_details:
                product = uow.product_repo.search_product_by_id(detail.product_id)
                if not product:
                    raise ValueError(f"No existe el producto con ID {detail.product_id}")
                
                stock_product = uow.product_repo.stock_actual(product.id)
                if detail.cant > stock_product.total_stock:
                    raise ValueError("No contamos con esta cantidad de stock.")
                
                total += product.precio * detail.cant
                productos_validados[detail.product_id] = product
            
            sale_id = uow.sale_repo.registrar_venta(
                Sale(num_caja=sale.num_caja,
                    total=total,
                    metodo_pago=sale.pay_method, 
                    ref=sale.ref, 
                    estado=sale.state)
                )
            for detail in sale_details:
                product = product[detail.product_id]
                uow.sale_detail_repo.registrar_detalles_de_venta(
                    Sale_Detail(sku=detail.sku, 
                                cant=detail.cant, 
                                price_uni=product.precio, 
                                subtotal=detail.cant * product.precio,
                                sale_id=sale_id,
                                product_id=detail.product_id)
                )
                
                uow.stock_movement_repo.registrar_movimiento(
                    Stock_Movement(num_caja=sale.num_caja, 
                    motivo="Venta", 
                    delta_stock=-abs(detail.cant), 
                    ref=sale.ref),
                    product_id=detail.product_id
                )
                
            uow.commit()