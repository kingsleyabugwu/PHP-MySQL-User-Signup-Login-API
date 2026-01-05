from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
import uuid


class Ebook(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    author: str
    price: int
    category: str
    description: str
    cover: str
    rating: float = Field(default=0.0, ge=0, le=5)
    bestseller: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class EbookCreate(BaseModel):
    title: str
    author: str
    price: int
    category: str
    description: str
    cover: str
    rating: float = Field(default=0.0, ge=0, le=5)
    bestseller: bool = Field(default=False)


class EbookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    price: Optional[int] = None
    category: Optional[str] = None
    description: Optional[str] = None
    cover: Optional[str] = None
    rating: Optional[float] = None
    bestseller: Optional[bool] = None


class Testimonial(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    role: str
    content: str
    rating: int = Field(ge=1, le=5)
    avatar: str
    approved: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class TestimonialCreate(BaseModel):
    name: str
    role: str
    content: str
    rating: int = Field(ge=1, le=5)


class Order(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    ebook_id: str
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None
    whatsapp_number: Optional[str] = None
    status: str = Field(default="pending")
    created_at: datetime = Field(default_factory=datetime.utcnow)


class OrderCreate(BaseModel):
    ebook_id: str
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None
    whatsapp_number: Optional[str] = None
