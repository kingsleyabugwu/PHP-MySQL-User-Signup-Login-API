import React from 'react';
import { Star, ShoppingCart } from 'lucide-react';

const EbookCard = ({ ebook }) => {
  const handleBuyNow = () => {
    const message = encodeURIComponent(
      `Hi! I'm interested in purchasing "${ebook.title}" by ${ebook.author} (₦${ebook.price.toLocaleString()})`
    );
    window.open(`https://wa.me/c/2347026854015?text=${message}`, '_blank');
  };

  return (
    <div className="ebook-card">
      {ebook.bestseller && (
        <div className="bestseller-badge">
          <Star size={14} fill="currentColor" />
          Bestseller
        </div>
      )}
      <div className="ebook-cover-wrapper">
        <img 
          src={ebook.cover} 
          alt={ebook.title}
          className="ebook-cover"
        />
      </div>
      <div className="ebook-info">
        <span className="ebook-category">{ebook.category}</span>
        <h3 className="ebook-title">{ebook.title}</h3>
        <p className="ebook-author">by {ebook.author}</p>
        <p className="ebook-description">{ebook.description}</p>
        <div className="ebook-footer">
          <div className="ebook-rating">
            <Star size={16} fill="rgb(218, 255, 1)" color="rgb(218, 255, 1)" />
            <span>{ebook.rating}</span>
          </div>
          <div className="ebook-price">₦{ebook.price.toLocaleString()}</div>
        </div>
        <button className="btn-primary" onClick={handleBuyNow}>
          <ShoppingCart size={18} />
          Buy Now
        </button>
      </div>
    </div>
  );
};

export default EbookCard;