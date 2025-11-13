import React from 'react';
import { Container, Row, Col, Card } from 'react-bootstrap';
import LikeDislikeButton from '../components/LikeDislikeButton';
import FollowButton from '../components/FollowButton';
import CommentSection from '../components/CommentSection';

const Demo = () => {
  return (
    <Container className="mt-5">
      <h1 className="mb-4">Social Features Demo</h1>

      <Row>
        <Col md={6} className="mb-4">
          <Card>
            <Card.Header>
              <h3>Like & Dislike Demo</h3>
            </Card.Header>
            <Card.Body>
              <p>Try the like and dislike buttons below:</p>
              <LikeDislikeButton
                contentType="page"
                objectId={1}
                initialLikes={15}
                initialDislikes={2}
              />
            </Card.Body>
          </Card>
        </Col>

        <Col md={6} className="mb-4">
          <Card>
            <Card.Header>
              <h3>Follow User Demo</h3>
            </Card.Header>
            <Card.Body>
              <p>Follow other users:</p>
              <div className="d-flex gap-2 flex-wrap">
                <FollowButton userId={1} userName="John" initialFollowing={false} />
                <FollowButton userId={2} userName="Jane" initialFollowing={false} />
                <FollowButton userId={3} userName="Bob" initialFollowing={false} />
              </div>
            </Card.Body>
          </Card>
        </Col>
      </Row>

      <Row>
        <Col>
          <h2 className="mt-4 mb-3">Comments Demo</h2>
          <p>Leave a comment and interact with others:</p>
          <CommentSection contentType="page" objectId={1} />
        </Col>
      </Row>

      <Row className="mt-5">
        <Col>
          <Card className="bg-light">
            <Card.Body>
              <h4>Note</h4>
              <p className="mb-0">
                To use these features, you need to be logged in. Create a superuser account
                using the Django management command and login through the admin panel.
              </p>
            </Card.Body>
          </Card>
        </Col>
      </Row>
    </Container>
  );
};

export default Demo;
