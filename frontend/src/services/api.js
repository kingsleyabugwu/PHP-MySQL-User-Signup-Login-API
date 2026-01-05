import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API_BASE = `${BACKEND_URL}/api`;

const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Ebook APIs
export const getEbooks = async (params = {}) => {
  try {
    const response = await api.get('/ebooks', { params });
    return response.data;
  } catch (error) {
    console.error('Error fetching ebooks:', error);
    throw error;
  }
};

export const getEbookById = async (id) => {
  try {
    const response = await api.get(`/ebooks/${id}`);
    return response.data;
  } catch (error) {
    console.error('Error fetching ebook:', error);
    throw error;
  }
};

// Testimonial APIs
export const getTestimonials = async () => {
  try {
    const response = await api.get('/testimonials');
    return response.data;
  } catch (error) {
    console.error('Error fetching testimonials:', error);
    throw error;
  }
};

export const createTestimonial = async (data) => {
  try {
    const response = await api.post('/testimonials', data);
    return response.data;
  } catch (error) {
    console.error('Error creating testimonial:', error);
    throw error;
  }
};

// Category APIs
export const getCategories = async () => {
  try {
    const response = await api.get('/categories');
    return response.data;
  } catch (error) {
    console.error('Error fetching categories:', error);
    throw error;
  }
};

// Order APIs
export const createOrder = async (data) => {
  try {
    const response = await api.post('/orders', data);
    return response.data;
  } catch (error) {
    console.error('Error creating order:', error);
    throw error;
  }
};

export default api;
