from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import SessionLocal, Base, engine
from models import Signaler
from inference import predict_url

# =======================
# APP
# =======================
app = FastAPI()

# =======================
# DB
# =======================
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# =======================
# CORS
# =======================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =======================
# SCHEMAS
# =======================
class SignalRequest(BaseModel):
    url: str

class URLRequest(BaseModel):
    url: str

# =======================
# ROUTES
# =======================

# ➕ Enregistrer un signalement
@app.post("/signaler")
def create_signalement(
    data: SignalRequest,
    db: Session = Depends(get_db)
):
    signal = Signaler(url=data.url)
    db.add(signal)
    db.commit()
    db.refresh(signal)
    return signal

# 📄 Lister les signalements
@app.get("/signaler")
def get_signalements(db: Session = Depends(get_db)):
    return db.query(Signaler).all()

# 🔮 Prédiction phishing
@app.post("/predict")
def predict(request: URLRequest):
    label, prob = predict_url(request.url)

    return {
        "url": request.url,
        "label": label,
        "probability": round(float(prob), 4)
    }
