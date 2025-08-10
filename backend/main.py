"""The entry point for the FastAPI application."""

from fastapi import FastAPI
from core.config import setting
from db.session import engine

# Uncomment the following lines if you want to create_tables during startup.
# And not the help of alembic.

# from db.base_class import Base

# def create_tables():
#     Base.metadata.create_all(bind = engine)

from apis.base import api_router
from apps.base import app_router
from fastapi.staticfiles import StaticFiles

def include_routers(app):
    app.include_router(api_router)
    app.include_router(app_router)

def configure_static_files(app):
    app.mount("/static", StaticFiles(directory="static"), name="static")

def start_application():
    app = FastAPI(title= setting.PROJECT_NAME, version= setting.VERSION)
#   create_tables()
    include_routers(app)
    configure_static_files(app)  
    return app

app = start_application()

