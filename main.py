from fastapi import FastAPI
from database.db import Base, engine
from routes import user_routes, transaction_routes, summary_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance Tracker API")

app.include_router(user_routes.router)
app.include_router(transaction_routes.router)
app.include_router(summary_routes.router)