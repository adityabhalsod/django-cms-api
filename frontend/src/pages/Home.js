import React from 'react';
import { Container, Row, Col } from 'react-bootstrap';

const Home = () => {
  return (
    <Container className="mt-5">
      <Row>
        <Col>
          <h1>Welcome to Django CMS</h1>
          <p className="lead">
            A powerful content management system with social features built with Django and React.
          </p>
          
          <h2 className="mt-5">Features</h2>
          <ul>
            <li>✨ Full Django CMS integration</li>
            <li>👍 Like and Dislike functionality</li>
            <li>👥 User Follow system</li>
            <li>💬 Comments with nested replies</li>
            <li>🎨 Custom CMS plugins (Testimonials, Gallery, Contact Form, FAQ, CTA)</li>
            <li>📱 Responsive React frontend</li>
            <li>🐳 Docker containerization</li>
            <li>🗄️ PostgreSQL database</li>
          </ul>

          <h2 className="mt-5">Getting Started</h2>
          <p>
            Navigate to the <a href="/demo">Demo page</a> to see the social features in action.
            Visit the Django admin at <a href="http://localhost:8000/admin/" target="_blank" rel="noopener noreferrer">http://localhost:8000/admin/</a> to manage content.
          </p>
        </Col>
      </Row>
    </Container>
  );
};

export default Home;
