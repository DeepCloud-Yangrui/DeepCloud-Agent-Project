from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from .models import Product

class ProductRepository:
    def __init__(self,session:AsyncSession):
        self.session = session
        """Session 是 SQLAlchemy ORM 的核心枢纽，
        你可以把它理解为一次数据库会话的“工作台”。所
        有 ORM 对象的查询、修改和持久化操作，都围绕
        这个“工作台”展开。"""

    async def query_by_category(self,category:str | None) -> list[Product]:
        """根据分类查询产品"""

        # 1. 动态条件
        # 1.1 产品必须是上架的产品
        conditions=[Product.status == "active"]
        # 1.2 如果category不为空，添加分类查询条件
        if category:
            conditions.append(Product.category == category)

        # 2. 执行查询

        result=await self.session.scalars(       # self.session.execute() 是 SQLAlchemy ORM 中用于执行 SQL 语句的核心方法
            select(Product)
            .where(*conditions)
            # .where(Product.status == "active",Product.category == category)
            .order_by(Product.id.asc())     # asc升序排列，desc降序排列
        )

        return result.all()   # 把 SQLAlchemy 查询结果转换成一个 Python 列表并返回，通常用于 ORM 查询后直接拿到对象列表