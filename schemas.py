from pydantic import BaseModel, Field

class LibraryRecord(BaseModel):
    name: str = Field(..., min_length=1, examples=["Ahmad"])
    book_status: str = Field(..., max_length=20, examples=["available"], validation_alias="book status", serialization_alias="book status")
    book_name: str = Field(..., min_length=1, examples=["Python for Beginners"], validation_alias="book name", serialization_alias="book name")
    book_author: str = Field(..., min_length=1, examples=["John Doe"], validation_alias="book author", serialization_alias="book author")
    book_price: float = Field(..., ge=0.0, examples=[29.99], validation_alias="book price", serialization_alias="book price")

    # This configuration ensures Pydantic works with the JSON key spaces perfectly
    class Config:
        populate_by_name = True