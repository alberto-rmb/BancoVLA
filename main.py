import os
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import routers.routerUsuario as routerUsuario
import MODELS.etlexceptions as etlException

load_dotenv()
ENVIRONMENT = os.environ.get("ENVIRONMENT", "development")
IS_PRODUCTION = ENVIRONMENT.lower()=="production"

app = FastAPI(
    title="Mantenimiento de usuarios",
    docs_url=None if IS_PRODUCTION else "/docs",
    redoc_url=None if IS_PRODUCTION else "/redoc",
    openapi_url=None if IS_PRODUCTION else "/openapi.json",
    )


app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://bancovla-front-uif2.onrender.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(etlException.BusinessError)
def business_error_handler(request:Request, exc: etlException.BusinessError):
    return JSONResponse(
        status_code= exc.status_code,
        content={
            "codigo": exc.codigo,
            "mensaje": exc.mensaje
        }
    )

app.include_router(routerUsuario.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=False)