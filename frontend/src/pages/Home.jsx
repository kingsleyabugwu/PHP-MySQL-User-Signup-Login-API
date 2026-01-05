import React, { useState, useEffect } from 'react';
import { ArrowRight, BookOpen, Zap, Shield, Search } from 'lucide-react';
import EbookCard from '../components/EbookCard';
import TestimonialCard from '../components/TestimonialCard';
import { getEbooks, getTestimonials, getCategories } from '../services/api';

const Home = () => {
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [searchQuery, setSearchQuery] = useState('');
  const [ebooks, setEbooks] = useState([]);
  const [testimonials, setTestimonials] = useState([]);
  const [categories, setCategories] = useState(['All']);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Fetch initial data
  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const [ebooksData, testimonialsData, categoriesData] = await Promise.all([
          getEbooks(),
          getTestimonials(),
          getCategories()
        ]);
        
        setEbooks(ebooksData.ebooks || []);
        setTestimonials(testimonialsData.testimonials || []);
        setCategories(categoriesData.categories || ['All']);
        setError(null);
      } catch (err) {
        console.error('Error fetching data:', err);
        setError('Failed to load data. Please try again later.');
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  // Fetch ebooks when filters change
  useEffect(() => {
    const fetchFilteredEbooks = async () => {
      try {
        const params = {};
        if (selectedCategory !== 'All') {
          params.category = selectedCategory;
        }
        if (searchQuery) {
          params.search = searchQuery;
        }
        
        const ebooksData = await getEbooks(params);
        setEbooks(ebooksData.ebooks || []);
      } catch (err) {
        console.error('Error fetching filtered ebooks:', err);
      }
    };

    // Only fetch if not initial load
    if (!loading) {
      fetchFilteredEbooks();
    }
  }, [selectedCategory, searchQuery, loading]);

  const filteredEbooks = ebooks;

  return (
    <div className="landing-page">
      {/* Header */}
      <header className="header">
        <div className="container header-content">
          <div className="logo">
            <BookOpen size={28} color="rgb(218, 255, 1)" />
            <span>ReadIT</span>
          </div>
          <nav className="nav">
            <a href="#catalog" className="nav-link">Catalog</a>
            <a href="#how-it-works" className="nav-link">How It Works</a>
            <a href="#testimonials" className="nav-link">Reviews</a>
            <a 
              href="https://wa.me/c/2347026854015" 
              target="_blank" 
              rel="noopener noreferrer"
              className="btn-primary btn-small"
            >
              Buy on WhatsApp
            </a>
          </nav>
        </div>
      </header>

      {/* Hero Section */}
      <section className="hero">
        <div className="hero-overlay"></div>
        <div className="container hero-content">
          <div className="hero-text">
            <h1 className="hero-title">
              ReadIT.<br />
              <span className="accent-text">LearnIT.</span>
            </h1>
            <p className="hero-subtitle">
              Smart eBooks that upgrade your mindset, skills, and income.
            </p>
            <div className="hero-buttons">
              <a 
                href="https://wa.me/c/2347026854015" 
                target="_blank" 
                rel="noopener noreferrer"
                className="btn-primary btn-large"
              >
                Buy Now via WhatsApp
                <ArrowRight size={20} />
              </a>
              <a href="#catalog" className="btn-secondary btn-large">
                Browse Catalog
              </a>
            </div>
            <div className="hero-stats">
              <div className="stat-item">
                <div className="stat-number">500+</div>
                <div className="stat-label">Happy Readers</div>
              </div>
              <div className="stat-item">
                <div className="stat-number">100+</div>
                <div className="stat-label">Premium eBooks</div>
              </div>
              <div className="stat-item">
                <div className="stat-number">4.9★</div>
                <div className="stat-label">Average Rating</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Why Choose ReadIT */}
      <section className="section why-section">
        <div className="container">
          <div className="section-header">
            <h2 className="section-title">Why Choose ReadIT?</h2>
            <p className="section-subtitle">Your trusted partner for digital learning</p>
          </div>
          <div className="features-grid">
            <div className="feature-card">
              <div className="feature-icon">
                <Zap size={32} color="rgb(218, 255, 1)" />
              </div>
              <h3 className="feature-title">AI-Curated Knowledge</h3>
              <p className="feature-description">
                Every eBook is carefully selected to deliver practical, results-driven insights you can apply immediately.
              </p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">
                <ArrowRight size={32} color="rgb(218, 255, 1)" />
              </div>
              <h3 className="feature-title">Instant Access</h3>
              <p className="feature-description">
                No delays. Get your eBook delivered instantly after payment and start learning right away.
              </p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">
                <Shield size={32} color="rgb(218, 255, 1)" />
              </div>
              <h3 className="feature-title">Global Payments</h3>
              <p className="feature-description">
                Secure checkout via Paystack, PayPal, and Crypto—designed for international buyers.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* eBook Catalog */}
      <section id="catalog" className="section catalog-section">
        <div className="container">
          <div className="section-header">
            <h2 className="section-title">Browse Our Collection</h2>
            <p className="section-subtitle">Premium eBooks for growth-focused readers</p>
          </div>

          {/* Search and Filter */}
          <div className="catalog-controls">
            <div className="search-box">
              <Search size={20} color="rgb(161, 161, 170)" />
              <input
                type="text"
                placeholder="Search by title or author..."
                className="search-input"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
              />
            </div>
            <div className="category-filters">
              {categories.map(category => (
                <button
                  key={category}
                  className={`filter-btn ${selectedCategory === category ? 'active' : ''}`}
                  onClick={() => setSelectedCategory(category)}
                >
                  {category}
                </button>
              ))}
            </div>
          </div>

          <div className="ebooks-grid">
            {loading ? (
              <div className="loading-message">Loading eBooks...</div>
            ) : filteredEbooks.length > 0 ? (
              filteredEbooks.map(ebook => (
                <EbookCard key={ebook.id} ebook={ebook} />
              ))
            ) : (
              <div className="no-results">
                <p>No eBooks found matching your criteria.</p>
              </div>
            )}
          </div>
        </div>
      </section>

      {/* Testimonials */}
      <section id="testimonials" className="section testimonials-section">
        <div className="container">
          <div className="section-header">
            <h2 className="section-title">What Our Readers Say</h2>
            <p className="section-subtitle">Join hundreds of satisfied customers</p>
          </div>
          <div className="testimonials-grid">
            {loading ? (
              <div className="loading-message">Loading testimonials...</div>
            ) : testimonials.length > 0 ? (
              testimonials.map(testimonial => (
                <TestimonialCard key={testimonial.id} testimonial={testimonial} />
              ))
            ) : (
              <div className="no-results">No testimonials available.</div>
            )}
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section id="how-it-works" className="section how-section">
        <div className="container">
          <div className="section-header">
            <h2 className="section-title">How It Works</h2>
            <p className="section-subtitle">Get started in 3 simple steps</p>
          </div>
          <div className="steps-grid">
            <div className="step-card">
              <div className="step-number">1</div>
              <h3 className="step-title">Choose Your eBook</h3>
              <p className="step-description">
                Browse our premium collection built for growth-focused readers.
              </p>
            </div>
            <div className="step-card">
              <div className="step-number">2</div>
              <h3 className="step-title">Pay Securely</h3>
              <p className="step-description">
                Complete payment via WhatsApp using your preferred gateway.
              </p>
            </div>
            <div className="step-card">
              <div className="step-number">3</div>
              <h3 className="step-title">Get Instant Delivery</h3>
              <p className="step-description">
                Your eBook is sent directly to you—fast and hassle-free.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="section cta-section">
        <div className="container">
          <div className="cta-content">
            <h2 className="cta-title">Ready to Invest in Yourself?</h2>
            <p className="cta-subtitle">Knowledge pays the best interest. Start today.</p>
            <a 
              href="https://wa.me/c/2347026854015" 
              target="_blank" 
              rel="noopener noreferrer"
              className="btn-primary btn-large"
            >
              Chat on WhatsApp & Pay
              <ArrowRight size={20} />
            </a>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="footer">
        <div className="container">
          <div className="footer-content">
            <div className="footer-brand">
              <div className="logo">
                <BookOpen size={28} color="rgb(218, 255, 1)" />
                <span>ReadIT</span>
              </div>
              <p className="footer-tagline">LearnIT. Smart eBooks for Smart People.</p>
            </div>
            <div className="footer-links">
              <div className="footer-column">
                <h4 className="footer-heading">Quick Links</h4>
                <a href="#catalog" className="footer-link">Browse Catalog</a>
                <a href="#how-it-works" className="footer-link">How It Works</a>
                <a href="#testimonials" className="footer-link">Reviews</a>
              </div>
              <div className="footer-column">
                <h4 className="footer-heading">Contact</h4>
                <a href="https://wa.me/c/2347026854015" target="_blank" rel="noopener noreferrer" className="footer-link">WhatsApp</a>
                <a href="mailto:info@readit.com" className="footer-link">Email Us</a>
              </div>
            </div>
          </div>
          <div className="footer-bottom">
            <p>© 2026 ReadIT. LearnIT. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default Home;