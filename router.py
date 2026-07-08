import json
import os
from fastapi import APIRouter, HTTPException, status
from typing import List
import schemas

router = APIRouter()
DB_FILE = "user.json"

def load_db() -> list:
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_db(data: list):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

# ==========================================
# POST (Create using LibraryRecordCreate)
# ==========================================
@router.post("/records/", response_model=schemas.LibraryRecordResponse, status_code=status.HTTP_201_CREATED)
async def create_record(record: schemas.LibraryRecordCreate):
    db = load_db()
    if any(item["name"].lower() == record.name.lower() for item in db):
        raise HTTPException(status_code=400, detail=f"Record for {record.name} already exists.")
    
    db.append(record.model_dump(by_alias=True))
    save_db(db)
    return record

# ==========================================
# GET (Read using LibraryRecordResponse)
# ==========================================
@router.get("/records/", response_model=List[schemas.LibraryRecordResponse])
async def get_all_records():
    return load_db()

@router.get("/records/{name}", response_model=schemas.LibraryRecordResponse, responses={404: {"model": schemas.ErrorResponse}})
async def get_record_by_name(name: str):
    db = load_db()
    record = next((item for item in db if item["name"].lower() == name.lower()), None)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record

# ==========================================
# PUT (Full update using LibraryRecordCreate)
# ==========================================
@router.put("/records/{name}", response_model=schemas.LibraryRecordResponse, responses={404: {"model": schemas.ErrorResponse}})
async def replace_record(name: str, updated_record: schemas.LibraryRecordCreate):
    db = load_db()
    idx = next((i for i, item in enumerate(db) if item["name"].lower() == name.lower()), None)
    
    if idx is None:
        raise HTTPException(status_code=404, detail="Record not found")
    
    db[idx] = updated_record.model_dump(by_alias=True)
    save_db(db)
    return updated_record

# ==========================================
# PATCH (Clean, Type-Safe Body Update using LibraryRecordUpdate)
# ==========================================
@router.patch("/records/{name}", response_model=schemas.LibraryRecordResponse, responses={404: {"model": schemas.ErrorResponse}})
async def patch_record(name: str, payload: schemas.LibraryRecordUpdate):
    db = load_db()
    record = next((item for item in db if item["name"].lower() == name.lower()), None)
    
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    
    # Extract only the data fields that the user explicitly sent
    update_data = payload.model_dump(exclude_unset=True)
    
    # Map the Python fields back to their string counterparts with spaces
    if "name" in update_data: record["name"] = update_data["name"]
    if "book_status" in update_data: record["book status"] = update_data["book_status"]
    if "book_name" in update_data: record["book name"] = update_data["book_name"]
    if "book_author" in update_data: record["book author"] = update_data["book_author"]
    if "book_price" in update_data: record["book price"] = update_data["book_price"]
        
    save_db(db)
    return record

# ==========================================
# DELETE (Remove record)
# ==========================================
@router.delete("/records/{name}", responses={404: {"model": schemas.ErrorResponse}})
async def delete_record(name: str):
    db = load_db()
    record = next((item for item in db if item["name"].lower() == name.lower()), None)
    
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
        
    db.remove(record)
    save_db(db)
    return {"message": f"Record for {name} has been successfully deleted"}