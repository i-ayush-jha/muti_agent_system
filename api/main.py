from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from orchestrator.flow import process_input
from agents.pdf_agent import process_pdf

app = FastAPI()

# ✅ Allow frontend (HTML UI) to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================
# 🔹 TEXT / JSON / EMAIL API
# ============================
@app.post("/process")
async def process(data: str):
    try:
        result = process_input(data)
        return result
    except Exception as e:
        return {
            "error": str(e)
        }

# ============================
# 🔹 FILE UPLOAD API (PDF)
# ============================
@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    try:
        content = await file.read()

        result = process_pdf(content)

        return {
            "filename": file.filename,
            "detected_type": "pdf",
            "result": result
        }

    except Exception as e:
        return {
            "filename": file.filename,
            "error": str(e)
        }

# ============================
# 🔹 ROOT (OPTIONAL TEST)
# ============================
@app.get("/")
def home():
    return {"message": "API is running 🚀"}