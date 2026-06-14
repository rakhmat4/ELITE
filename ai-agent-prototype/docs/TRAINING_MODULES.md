# Training Modules Structure Guide

## Cara Menambahkan Modul Training

### Format File

Modul training dapat berupa:
- **PDF** - Format optimal untuk dokumentasi
- **DOCX** - Microsoft Word documents
- **PPTX** - Presentasi PowerPoint
- **TXT/MD** - Plain text atau Markdown

### Struktur Modul

```
training-modules/
├── workflow/
│   ├── penerimaan-barang.pdf
│   ├── distribusi-barang.pdf
│   └── return-barang.pdf
├── sistem/
│   ├── sistem-inventori.docx
│   ├── sistem-kas.docx
│   └── sistem-point-of-sale.docx
└── sop/
    ├── penanganan-komplain.pdf
    ├── customer-service.pdf
    └── quality-control.pdf
```

### Upload via Web Interface

1. Login ke http://localhost:3000
2. Navigasi ke "Modul Training"
3. Klik "Upload Modul Baru"
4. Pilih file dan isi metadata:
   - Title
   - Description
   - Category (workflow/sistem/sop)
   - Tags
5. Submit

### Upload via API

```bash
curl -X POST http://localhost:8000/api/v1/modules/upload \
  -F "file=@path/to/module.pdf" \
  -F "title=Workflow Penerimaan Barang" \
  -F "category=workflow" \
  -F "tags=distribusi,warehouse,barang"
```

### Upload via CLI

```bash
# Batch upload
python cli-integration/main.py upload-modules --directory ./training-modules/
```

## Metadata Modul

Setiap modul harus memiliki:

```json
{
  "title": "Workflow Penerimaan Barang",
  "description": "Panduan lengkap prosedur penerimaan barang di warehouse",
  "category": "workflow",
  "tags": ["distribusi", "warehouse", "barang", "receiving"],
  "author": "PT Mayora",
  "version": "1.0",
  "status": "active"
}
```

## Best Practices

1. **Gunakan Title yang Deskriptif** - Memudahkan pencarian
2. **Tambahkan Deskripsi Lengkap** - Membantu AI memahami konteks
3. **Gunakan Tags yang Relevan** - Maksimal 10 tags per modul
4. **Update Secara Berkala** - Versioning yang jelas
5. **Maintain Konsistensi** - Format dan struktur yang sama

## Contoh Modul

### Workflow Module

**Filename:** `penerimaan-barang.pdf`

Konten yang harus ada:
1. Overview proses
2. Langkah-langkah detail
3. Stakeholder dan tanggung jawab
4. Timeline estimasi
5. Sistem yang digunakan
6. Contact person

### SOP Module

**Filename:** `penanganan-komplain.pdf`

Konten yang harus ada:
1. Tujuan SOP
2. Scope dan batasan
3. Step-by-step procedure
4. Do's (yang boleh)
5. Don'ts (yang tidak boleh)
6. Escalation path
7. Approval authority

### Sistem Module

**Filename:** `sistem-inventori.docx`

Konten yang harus ada:
1. Deskripsi sistem
2. Fitur-fitur utama
3. User interface guide
4. Proses entry data
5. Reporting features
6. Troubleshooting
