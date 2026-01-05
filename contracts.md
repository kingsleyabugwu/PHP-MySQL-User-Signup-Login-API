# ReadIT Backend Integration Contracts

## Current Mock Data (to be replaced)
Located in: `/app/frontend/src/mock.js`

### 1. mockEbooks
- 6 sample eBooks with: id, title, author, price, category, description, cover (image URL), rating, bestseller flag
- Categories: Finance, Business, Technology, Productivity, Self-Improvement

### 2. mockTestimonials
- 3 customer testimonials with: id, name, role, content, rating, avatar initials

### 3. categories
- Array of category names for filtering

## Backend API Contracts

### Base URL
All endpoints prefixed with `/api`

### 1. eBooks Endpoints

#### GET /api/ebooks
Get all eBooks with optional filtering
- Query params: 
  - `category` (optional): Filter by category
  - `search` (optional): Search by title or author
- Response: `{ ebooks: [EbookObject], count: number }`

#### GET /api/ebooks/:id
Get single eBook by ID
- Response: `EbookObject`

#### POST /api/ebooks (Admin only - for future)
Create new eBook
- Body: `{ title, author, price, category, description, cover, rating, bestseller }`
- Response: `EbookObject`

#### PUT /api/ebooks/:id (Admin only - for future)
Update eBook
- Body: Partial eBook fields
- Response: `EbookObject`

#### DELETE /api/ebooks/:id (Admin only - for future)
Delete eBook
- Response: `{ message: "success" }`

### 2. Testimonials Endpoints

#### GET /api/testimonials
Get all testimonials
- Response: `{ testimonials: [TestimonialObject] }`

#### POST /api/testimonials
Create new testimonial (for user submissions)
- Body: `{ name, role, content, rating }`
- Response: `TestimonialObject`

### 3. Categories Endpoint

#### GET /api/categories
Get all unique categories
- Response: `{ categories: [string] }`

### 4. Orders Endpoint (WhatsApp Integration)

#### POST /api/orders
Create order record when user clicks "Buy Now"
- Body: `{ ebook_id, customer_name, customer_email, whatsapp_number }`
- Response: `{ order_id, message }`

## MongoDB Models

### Ebook Schema
```
{
  title: String (required),
  author: String (required),
  price: Number (required),
  category: String (required),
  description: String (required),
  cover: String (URL),
  rating: Number (default: 0),
  bestseller: Boolean (default: false),
  createdAt: Date,
  updatedAt: Date
}
```

### Testimonial Schema
```
{
  name: String (required),
  role: String (required),
  content: String (required),
  rating: Number (required, 1-5),
  avatar: String (initials),
  approved: Boolean (default: false),
  createdAt: Date
}
```

### Order Schema
```
{
  ebook_id: ObjectId (ref: Ebook),
  customer_name: String,
  customer_email: String,
  whatsapp_number: String,
  status: String (enum: pending, completed, cancelled),
  createdAt: Date
}
```

## Frontend Integration Changes

### Files to Update
1. `/app/frontend/src/pages/Home.jsx`
   - Replace mock imports with API calls
   - Add useEffect to fetch ebooks on mount
   - Update filter/search to work with API
   - Keep local state for UI interactions

2. `/app/frontend/src/components/EbookCard.jsx`
   - Update Buy Now to optionally record order in backend
   - Keep WhatsApp redirect functionality

### API Service Layer
Create: `/app/frontend/src/services/api.js`
- Centralized axios instance with baseURL
- Functions: getEbooks(params), getTestimonials(), getCategories()

## Implementation Order
1. Create MongoDB models (Ebook, Testimonial, Order)
2. Seed database with mock data
3. Implement GET endpoints first
4. Create API service in frontend
5. Update Home.jsx to use API calls
6. Remove mock.js imports
7. Test integration
8. Implement POST endpoints for orders (optional)

## Environment Variables
Already configured:
- MONGO_URL: MongoDB connection
- REACT_APP_BACKEND_URL: Frontend to backend communication

## Error Handling
- Backend: Try-catch blocks with meaningful error messages
- Frontend: Display error states in UI, fallback to empty arrays
