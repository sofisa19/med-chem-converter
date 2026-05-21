from fastapi import FastAPI
from src.routers import concentration, substance, osmolality
import uvicorn

app = FastAPI(title="Chemical Converter API")


app.include_router(concentration.router)
app.include_router(substance.router)
app.include_router(osmolality.router)

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)