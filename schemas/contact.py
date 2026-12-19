from pydantic import BaseModel, Field, EmailStr, HttpUrl # インポート
from datetime import datetime

class ContactList(BaseModel):
    id: int
    name: str = Field(..., min_length=2, max_length=50)
    created_at: datetime
    class Config:
        from_attributes = True

class ContactBase(BaseModel): # 継承
    name: str = Field(..., min_length=2, max_length=50) # 必須、2文字～50文字
    email: EmailStr # メール
    url: HttpUrl | None = Field(default=None)
    gender: int = Field(..., strict=True, ge=0, le=2)
    message: str = Field(..., max_length=200)
    is_enabled: bool = Field(default=False)
    class Config:
        from_attributes = True

    id: int
    created_at: datetime

class ContactDetail(ContactBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class ContactCreate(ContactBase):
    pass