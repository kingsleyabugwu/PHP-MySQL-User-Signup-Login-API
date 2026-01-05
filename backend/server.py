from fastapi import FastAPI, APIRouter, HTTPException, Query
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from typing import List, Optional
from datetime import datetime

from models import (
    Ebook, EbookCreate, EbookUpdate,
    Testimonial, TestimonialCreate,
    Order, OrderCreate
)
from seed_data import seed_ebooks, seed_testimonials


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Root endpoint
@api_router.get("/")
async def root():
    return {"message": "ReadIT API - LearnIT"}


# ========================================
# EBOOK ENDPOINTS
# ========================================

@api_router.get("/ebooks")
async def get_ebooks(
    category: Optional[str] = Query(None, description="Filter by category"),
    search: Optional[str] = Query(None, description="Search by title or author")
):
    """Get all ebooks with optional filtering"""
    try:
        query = {}
        
        # Category filter
        if category and category != "All":
            query["category"] = category
        
        # Search filter
        if search:
            query["$or"] = [
                {"title": {"$regex": search, "$options": "i"}},
                {"author": {"$regex": search, "$options": "i"}}
            ]
        
        ebooks = await db.ebooks.find(query).to_list(1000)
        ebooks_list = [Ebook(**ebook) for ebook in ebooks]
        
        return {
            "ebooks": ebooks_list,
            "count": len(ebooks_list)
        }
    except Exception as e:
        logging.error(f"Error fetching ebooks: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@api_router.get("/ebooks/{ebook_id}")
async def get_ebook(ebook_id: str):
    """Get single ebook by ID"""
    try:
        ebook = await db.ebooks.find_one({"id": ebook_id})
        if not ebook:
            raise HTTPException(status_code=404, detail="Ebook not found")
        return Ebook(**ebook)
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error fetching ebook: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@api_router.post("/ebooks", response_model=Ebook)
async def create_ebook(ebook_data: EbookCreate):
    """Create new ebook (Admin)"""
    try:
        ebook = Ebook(**ebook_data.dict())
        await db.ebooks.insert_one(ebook.dict())
        return ebook
    except Exception as e:
        logging.error(f"Error creating ebook: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@api_router.put("/ebooks/{ebook_id}", response_model=Ebook)
async def update_ebook(ebook_id: str, ebook_data: EbookUpdate):
    """Update ebook (Admin)"""
    try:
        update_data = {k: v for k, v in ebook_data.dict().items() if v is not None}
        update_data["updated_at"] = datetime.utcnow()
        
        result = await db.ebooks.find_one_and_update(
            {"id": ebook_id},
            {"$set": update_data},
            return_document=True
        )
        
        if not result:
            raise HTTPException(status_code=404, detail="Ebook not found")
        
        return Ebook(**result)
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error updating ebook: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@api_router.delete("/ebooks/{ebook_id}")
async def delete_ebook(ebook_id: str):
    """Delete ebook (Admin)"""
    try:
        result = await db.ebooks.delete_one({"id": ebook_id})
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Ebook not found")
        return {"message": "Ebook deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error deleting ebook: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ========================================
# TESTIMONIAL ENDPOINTS
# ========================================

@api_router.get("/testimonials")
async def get_testimonials():
    """Get all approved testimonials"""
    try:
        testimonials = await db.testimonials.find({"approved": True}).to_list(1000)
        return {
            "testimonials": [Testimonial(**t) for t in testimonials]
        }
    except Exception as e:
        logging.error(f"Error fetching testimonials: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@api_router.post("/testimonials", response_model=Testimonial)
async def create_testimonial(testimonial_data: TestimonialCreate):
    """Create new testimonial (User submission)"""
    try:
        # Generate avatar initials from name
        name_parts = testimonial_data.name.split()
        avatar = "".join([part[0].upper() for part in name_parts[:2]])
        
        testimonial = Testimonial(
            **testimonial_data.dict(),
            avatar=avatar,
            approved=False  # Requires admin approval
        )
        
        await db.testimonials.insert_one(testimonial.dict())
        return testimonial
    except Exception as e:
        logging.error(f"Error creating testimonial: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ========================================
# CATEGORY ENDPOINT
# ========================================

@api_router.get("/categories")
async def get_categories():
    """Get all unique categories"""
    try:
        categories = await db.ebooks.distinct("category")
        # Always include "All" at the beginning
        all_categories = ["All"] + sorted(categories)
        return {"categories": all_categories}
    except Exception as e:
        logging.error(f"Error fetching categories: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ========================================
# ORDER ENDPOINTS
# ========================================

@api_router.post("/orders", response_model=Order)
async def create_order(order_data: OrderCreate):
    """Create order record"""
    try:
        # Verify ebook exists
        ebook = await db.ebooks.find_one({"id": order_data.ebook_id})
        if not ebook:
            raise HTTPException(status_code=404, detail="Ebook not found")
        
        order = Order(**order_data.dict())
        await db.orders.insert_one(order.dict())
        
        return order
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error creating order: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@api_router.get("/orders")
async def get_orders():
    """Get all orders (Admin)"""
    try:
        orders = await db.orders.find().to_list(1000)
        return {
            "orders": [Order(**order) for order in orders],
            "count": len(orders)
        }
    except Exception as e:
        logging.error(f"Error fetching orders: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ========================================
# SEED DATA ENDPOINT
# ========================================

@api_router.post("/seed")
async def seed_database():
    """Seed the database with initial data"""
    try:
        # Check if already seeded
        ebook_count = await db.ebooks.count_documents({})
        if ebook_count > 0:
            return {"message": "Database already seeded", "ebook_count": ebook_count}
        
        # Insert ebooks
        from models import Ebook
        ebooks = [Ebook(**ebook_data).dict() for ebook_data in seed_ebooks]
        await db.ebooks.insert_many(ebooks)
        
        # Insert testimonials
        testimonials = [Testimonial(**test_data).dict() for test_data in seed_testimonials]
        await db.testimonials.insert_many(testimonials)
        
        return {
            "message": "Database seeded successfully",
            "ebooks_added": len(ebooks),
            "testimonials_added": len(testimonials)
        }
    except Exception as e:
        logging.error(f"Error seeding database: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()