import uvicorn
from fastapi import FastAPI

from app.core.config import settings
from app.core.logging import get_logger,configure_logging

from contextlib import asynccontextmanager

# 日志配置
configure_logging(settings.logging.level)

# 获取日志记录器
logger = get_logger(__name__)       #__name__表示当前模块名

# 生命周期管理（预留）
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"【{settings.app.name}】应用启动中...")
    from app.infra.database import check_database, close_database
    try:
        await check_database()
        yield
    finally:
        logger.info("应用关闭中... ")
        await close_database()


# 初始化fastapi
app=FastAPI(
    title=settings.app.name,
    debug=settings.app.debug,

    lifespan=lifespan,
)

from app.modules.product.router import router as product_router # 这里起别名，将来还有很多不同业务的router，避免名字冲突
app.include_router(product_router)


# 自己加的根目录
@app.get("/")
async def welcome():
    return {"msg":"Welcome to Agent Service API"}


#测试接口，用来做健康检查
@app.get("/healthy",summary="健康检查接口")
async def healthy() -> dict[str,str]:
    logger.info("健康检测接口正常调用。")
    return {"status":"ok"}

if __name__ == '__main__':
    uvicorn.run(
        "app.main:app",
        host=settings.app.host,
        port=settings.app.port,
        reload=False
    )