from pathlib import Path
import shutil
import uuid

from fastapi import (
    FastAPI,
    File,
    Form,
    UploadFile,
    HTTPException
)
from fastapi.middleware.cors import CORSMiddleware
from src.career_pipeline import (
    analyze_career
)


app = FastAPI(
    title="AI Career & Skill Gap Analyzer",
    description=(
        "AI-powered career analysis using "
        "Machine Learning, Agentic RAG and LLMs."
    ),
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:3000",
        "http://localhost:3000",
        "*"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]
)


UPLOAD_DIR = Path(
    "data/uploads"
)

UPLOAD_DIR.mkdir(
    parents=True,
    exist_ok=True
)


DATASET_PATH = (
    "data/raw/dataset.csv"
)


ALLOWED_EXTENSIONS = {
    ".pdf",
    ".txt"
}


MAX_FILE_SIZE = 5 * 1024 * 1024


@app.get("/")
def root():

    return {
        "message":
            "AI Career & Skill Gap Analyzer API",

        "status":
            "running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post("/analyze-career")
async def analyze_career_endpoint(

    resume: UploadFile = File(...),

    target_career: str = Form(...),

    internship_completed: bool = Form(...)
):

    # =====================================
    # Validate career
    # =====================================

    target_career = (
        target_career.strip()
    )

    if not target_career:

        raise HTTPException(
            status_code=400,
            detail=(
                "Target career cannot be empty."
            )
        )

    # =====================================
    # Validate filename
    # =====================================

    if not resume.filename:

        raise HTTPException(
            status_code=400,
            detail="Resume filename is missing."
        )

    file_extension = (
        Path(
            resume.filename
        ).suffix.lower()
    )

    if file_extension not in (
        ALLOWED_EXTENSIONS
    ):

        raise HTTPException(
            status_code=400,
            detail=(
                "Unsupported resume format. "
                "Only PDF and TXT are allowed."
            )
        )

    # =====================================
    # Read uploaded file
    # =====================================

    file_content = await resume.read()

    if not file_content:

        raise HTTPException(
            status_code=400,
            detail="Uploaded resume is empty."
        )

    # =====================================
    # File size validation
    # =====================================

    if len(file_content) > MAX_FILE_SIZE:

        raise HTTPException(
            status_code=413,
            detail=(
                "Resume file is too large. "
                "Maximum size is 5 MB."
            )
        )

    # =====================================
    # Generate unique filename
    # =====================================

    unique_filename = (
        f"{uuid.uuid4()}"
        f"{file_extension}"
    )

    file_path = (
        UPLOAD_DIR
        / unique_filename
    )

    try:

        # =================================
        # Save resume
        # =================================

        with file_path.open(
            "wb"
        ) as buffer:

            buffer.write(
                file_content
            )

        # =================================
        # Run career pipeline
        # =================================

        result = analyze_career(

            resume_path=str(
                file_path
            ),

            dataset_path=
                DATASET_PATH,

            target_career=
                target_career,

            internship_completed=
                internship_completed
        )

        return {
            "status":
                "success",

            "data":
                result
        }

    except FileNotFoundError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:

        print(
            "Career analysis error:",
            repr(e)
        )

        raise HTTPException(
            status_code=500,
            detail=(
                "Career analysis failed. "
                "Check the server logs."
            )
        )

    finally:

        # =================================
        # Delete temporary resume
        # =================================

        if file_path.exists():

            file_path.unlink()
from fastapi import (
    Depends,
    HTTPException,
    status
)

