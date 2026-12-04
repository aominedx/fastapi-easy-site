from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from api_v1.product.views import router as api_v1_router
from core.config import settings
from core.models import db_helper
from core.models.base import Base
from core.models import Product

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with db_helper.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(api_v1_router, prefix=settings.api_v1_prefix)


app.mount("/static", StaticFiles(directory="frontend"), name="static")


@app.get("/")
async def read_index():
    return FileResponse("frontend/index.html")


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True, reload_delay=1.0)
