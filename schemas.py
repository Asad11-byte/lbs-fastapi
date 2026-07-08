from pydantic import BaseModel, Field
from typing import Optional

# --- 1. Shared Base Model ---
class LibraryRecordBase(BaseModel):
    """Fields shared across all lifecycles."""
    name: str = Field(..., min_length=1, examples=["Ahmad"])
    book_name: str = Field(..., min_length=1, examples=["Python for Beginners"], validation_alias="book name", serialization_alias="book name")
    book_author: str = Field(..., min_length=1, examples=["John Doe"], validation_alias="book author", serialization_alias="book author")
    book_price: float = Field(..., ge=0.0, examples=[29.99], validation_alias="book price", serialization_alias="book price")

    class Config:
        populate_by_name = True

# --- 2. Create Schema (POST) ---
class LibraryRecordCreate(LibraryRecordBase):
    """When creating a new record, it defaults to 'available'."""
    book_status: str = Field(default="available", validation_alias="book status", serialization_alias="book status")

# --- 3. Update Schema (PATCH) ---
class LibraryRecordUpdate(BaseModel):
    """For partial updates. Every single field is optional."""
    name: Optional[str] = Field(default=None, min_length=1)
    book_status: Optional[str] = Field(default=None, validation_alias="book status", serialization_alias="book status")
    book_name: Optional[str] = Field(default=None, validation_alias="book name", serialization_alias="book name")
    book_author: Optional[str] = Field(default=None, validation_alias="book author", serialization_alias="book author")
    book_price: Optional[float] = Field(default=None, ge=0.0, validation_alias="book price", serialization_alias="book price")

    class Config:
        populate_by_name = True

# --- 4. Response Schema (GET / Outbound) ---
class LibraryRecordResponse(LibraryRecordBase):
    """What the API returns to the client."""
    book_status: str = Field(..., validation_alias="book status", serialization_alias="book status")


# --- 5. Enhanced Documentation Error Schemas ---
class ErrorResponse(BaseModel):
    """Explicit layout for custom HTTPExceptions like 404."""
    detail: str = Field(..., examples=["Record not found"])