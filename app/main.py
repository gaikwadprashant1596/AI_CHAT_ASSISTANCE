from fastapi import FastAPI
from app.routes.chat import router as chat_router

app = FastAPI() 
# my name is prashant
# my surname is gaikwad

# ✅ IMPORTANT: prefix = /api/v1
app.include_router(chat_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "working"}