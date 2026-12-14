import uvicorn
from fastapi import FastAPI

from app.core.logging import configure_logging,get_logger
from app.core.config import settings


#初始化日志
configure_logging(settings.logging.level)
logger = get_logger(__name__)

#初始化FastAPI
app=FastAPI(
    title=settings.app.name,
    debug=settings.app.debug,
)

#测试
@app.get("/health",summary="健康测试接口")
async def health() ->dict[str,str]:
    logger.info("执行")
    return {"status":"ok"}

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.app.host,
        port=settings.app.port,
        reload=False
    )



