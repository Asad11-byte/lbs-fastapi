import json
import os
from fastapi import APIRouter, HTTPException, status
from typing import List
import schemas

router = APIRouter()
DB_FILE = "user.json"

# --- Database Helpers ---
def load_db() -> list:
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_db(data: list):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

# ==========================================
# 1. POST (Create a new record)
# ==========================================
@router.post("/records/", response_model=schemas.LibraryRecord, status_code=status.HTTP_201_CREATED)
async def create_record(record: schemas.LibraryRecord):
    db = load_db()
    
    # Check if a record for this person already exists
    if any(item["name"].lower() == record.name.lower() for item in db):
        raise HTTPException(status_code=400, detail=f"Record for {record.name} already exists.")
    
    # model_dump(by_alias=True) ensures spaces are kept when writing back to JSON
    db.append(record.model_dump(by_alias=True))
    save_db(db)
    return record

# ==========================================
# 2. GET (Read records)
# ==========================================
@router.get("/records/", response_model=List[schemas.LibraryRecord])
async def get_all_records():
    return load_db()

@router.get("/records/{name}", response_model=schemas.LibraryRecord)
async def get_record_by_name(name: str):
    db = load_db()
    record = next((item for item in db if item["name"].lower() == name.lower()), None)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record

# ==========================================
# 3. PUT (Full update by user name)
# ==========================================
@router.put("/records/{name}", response_model=schemas.LibraryRecord)
async def replace_record(name: str, updated_record: schemas.LibraryRecord):
    db = load_db()
    idx = next((i for i, item in enumerate(db) if item["name"].lower() == name.lower()), None)
    
    if idx is None:
        raise HTTPException(status_code=404, detail="Record not found")
    
    db[idx] = updated_record.model_dump(by_alias=True)
    save_db(db)
    return updated_record

# ==========================================
# 4. PATCH (Partial update, e.g., change status or price)
# ==========================================
@router.patch("/records/{name}", response_model=schemas.LibraryRecord)
async def patch_record(name: str, book_status: str = None, book_price: float = None):
    db = load_db()
    record = next((item for item in db if item["name"].lower() == name.lower()), None)
    
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    
    if book_status is not None:
        record["book status"] = book_status
    if book_price is not None:
        record["book price"] = book_price
        
    save_db(db)
    return record

# ==========================================
# 5. DELETE (Remove record)
# ==========================================
@router.delete("/records/{name}")
async def delete_record(name: str):
    db = load_db()
    record = next((item for item in db if item["name"].lower() == name.lower()), None)
    
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
        
    db.remove(record)
    save_db(db)
    return {"message": f"Record for {name} has been successfully deleted"}