import React from 'react';
import { Star } from 'lucide-react';

const TestimonialCard = ({ testimonial }) => {
  return (
    <div className="testimonial-card">
      <div className="testimonial-stars">
        {[...Array(testimonial.rating)].map((_, i) => (
          <Star key={i} size={16} fill="rgb(218, 255, 1)" color="rgb(218, 255, 1)" />
        ))}
      </div>
      <p className="testimonial-content">"{testimonial.content}"</p>
      <div className="testimonial-author">
        <div className="testimonial-avatar">{testimonial.avatar}</div>
        <div>
          <div className="testimonial-name">{testimonial.name}</div>
          <div className="testimonial-role">{testimonial.role}</div>
        </div>
      </div>
    </div>
  );
};

export default TestimonialCard;