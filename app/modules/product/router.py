from fastapi import APIRouter,Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.product.schemas import ProductResponse
from app.modules.product.service import ProductService
from app.infra.database import get_session

router = APIRouter(prefix="/api/v1/products",tags=["产品管理的相关接口"])

# 抽取公共函数，来生成service
def get_product_service(session:AsyncSession=Depends(get_session)):
    service=ProductService(session)
    yield service
@router.get("",response_model=list[ProductResponse])
async def list_products(
        category:str|None =None,
        service:ProductService=Depends(get_product_service)      # 创建需要session，那么session函数从哪来呢->依赖注入
) -> list[ProductResponse]:
    # 1.创建service
    # service = ProductService(session)
    # 2.执行查询
    products = await service.list_products(category)
    return products     # 这里有波浪线提示，显示的是返回的类型不是需要的。不用担心fastapi会自动把product转成ProductResponse

