from fastapi import APIRouter, File, UploadFile, HTTPException, Query
from typing import List, Optional
from pydantic import BaseModel
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

class ModuleResponse(BaseModel):
    id: str
    title: str
    description: str
    category: str
    status: str
    created_at: str
    updated_at: str

class ModuleDetailResponse(ModuleResponse):
    content: str
    tags: List[str]
    author: str
    version: str

# Mock data - akan diganti dengan database
MOCK_MODULES = [
    {
        "id": "mod_001",
        "title": "Workflow Distribusi Barang",
        "description": "Panduan lengkap workflow fisik distribusi barang dari warehouse ke retail",
        "category": "workflow",
        "status": "active",
        "created_at": "2024-01-01",
        "updated_at": "2024-01-10"
    },
    {
        "id": "mod_002",
        "title": "Sistem Manajemen Inventori",
        "description": "Panduan penggunaan sistem inventori online",
        "category": "sistem",
        "status": "active",
        "created_at": "2024-01-02",
        "updated_at": "2024-01-10"
    },
    {
        "id": "mod_003",
        "title": "SOP Penanganan Komplain Pelanggan",
        "description": "Standar operasional prosedur penanganan komplain",
        "category": "sop",
        "status": "active",
        "created_at": "2024-01-03",
        "updated_at": "2024-01-10"
    }
]

@router.get("/", response_model=List[ModuleResponse])
async def list_modules(
    category: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    """
    List semua modul training dengan filter optional
    """
    filtered = MOCK_MODULES
    
    if category:
        filtered = [m for m in filtered if m["category"] == category]
    if status:
        filtered = [m for m in filtered if m["status"] == status]
    
    return filtered[skip:skip+limit]

@router.get("/{module_id}", response_model=ModuleDetailResponse)
async def get_module(module_id: str):
    """
    Get detail modul training
    """
    for module in MOCK_MODULES:
        if module["id"] == module_id:
            return {
                **module,
                "content": "Detail content modul...",
                "tags": ["training", "distribusi"],
                "author": "PT Mayora",
                "version": "1.0"
            }
    raise HTTPException(status_code=404, detail="Module not found")

@router.post("/upload")
async def upload_module(file: UploadFile = File(...)):
    """
    Upload modul training baru (PDF, DOCX, PPTX)
    """
    allowed_types = ["application/pdf", "application/vnd.openxmlformats-officedocument.wordprocessingml.document", "application/vnd.openxmlformats-officedocument.presentationml.presentation"]
    
    if file.content_type not in allowed_types:
        raise HTTPException(status_code=400, detail="Invalid file type")
    
    # TODO: Process file, extract content, store in DB
    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "module_id": "mod_new_001"
    }
