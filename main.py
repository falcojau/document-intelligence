from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.routers import documents
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# ── 1. Lifespan ───────────────────────────────────────────────────
@asynccontextmanager
async def lifespan(app: FastAPI):
    print(f"🚀 Running SMART DOCUMENT INTELLIGENCE API")
    yield                         # La app corre aquí
                                  # Al apagar → limpieza automática

# ── 2. App con lifespan ───────────────────────────────────────────
app = FastAPI(lifespan=lifespan)

@app.get("/health")
def health():
    return {"status": "ok"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── 3. Routers ──────────────────────────────────
app.include_router(documents.router, prefix="/api")

app.mount("/", StaticFiles(directory="static", html=True), name="static")