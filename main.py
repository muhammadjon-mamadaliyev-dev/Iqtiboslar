from fastapi import FastAPI
from app.db.base import engine, Base
from app.api import iqtibos_api
import uvicorn

Base.metadata.create_all(bind=engine)

app = FastAPI()


app.include_router(iqtibos_api.router)

if __name__ == '__main__':
    uvicorn.run(app)
