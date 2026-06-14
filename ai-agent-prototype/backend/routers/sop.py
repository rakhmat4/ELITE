from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter()

class SOPItem(BaseModel):
    id: str
    title: str
    description: str
    steps: List[str]
    do_and_donts: dict
    related_modules: List[str]

MOCK_SOPS = [
    {
        "id": "sop_001",
        "title": "Prosedur Penerimaan Barang",
        "description": "SOP lengkap penerimaan barang di gudang",
        "steps": [
            "Cek dokumen pengiriman",
            "Verifikasi kuantitas barang",
            "Inspeksi kondisi barang",
            "Input ke sistem inventori",
            "Penempatan barang di rak"
        ],
        "do_and_donts": {
            "do": ["Selalu verifikasi dokumen", "Catat semua barang masuk", "Lapor kerusakan segera"],
            "dont": ["Tidak boleh melewati verifikasi", "Tidak boleh input data yang salah"]
        },
        "related_modules": ["mod_001", "mod_002"]
    },
    {
        "id": "sop_002",
        "title": "Prosedur Penanganan Komplain",
        "description": "SOP untuk menangani komplain dari pelanggan",
        "steps": [
            "Dengarkan keluhan pelanggan dengan baik",
            "Catat detail komplain",
            "Verifikasi keaslian komplain",
            "Tentukan solusi",
            "Follow-up kepuasan pelanggan"
        ],
        "do_and_donts": {
            "do": ["Bersikap profesional", "Dengarkan dengan empati", "Berikan solusi cepat"],
            "dont": ["Jangan membantah pelanggan", "Jangan membuat janji yang tidak bisa dipenuhi"]
        },
        "related_modules": ["mod_003"]
    }
]

@router.get("/", response_model=List[SOPItem])
async def list_sops(category: Optional[str] = Query(None)):
    """
    List semua SOP
    """
    return MOCK_SOPS

@router.get("/{sop_id}", response_model=SOPItem)
async def get_sop(sop_id: str):
    """
    Get detail SOP
    """
    for sop in MOCK_SOPS:
        if sop["id"] == sop_id:
            return sop
    raise HTTPException(status_code=404, detail="SOP not found")
