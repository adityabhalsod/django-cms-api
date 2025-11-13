import React, { useState, useEffect } from 'react';
import { Card, Form, Button, ListGroup } from 'react-bootstrap';
import { getComments, createComment } from '../api/social';
import LikeDislikeButton from './LikeDislikeButton';

const CommentSection = ({ contentType, objectId }) => {
  const [comments, setComments] = useState([]);
  const [newComment, setNewComment] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    loadComments();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [contentType, objectId]);

  const loadComments = async () => {
    try {
      const response = await getComments(contentType, objectId);
      setComments(response.data.results || response.data);
    } catch (error) {
      console.error('Error loading comments:', error);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!newComment.trim()) return;

    setLoading(true);
    try {
      await createComment({
        content_type: contentType,
        object_id: objectId,
        text: newComment,
      });
      setNewComment('');
      loadComments();
    } catch (error) {
      console.error('Error creating comment:', error);
      alert('Please login to comment');
    }
    setLoading(false);
  };

  return (
    <Card className="mt-4">
      <Card.Header>
        <h5>Comments ({comments.length})</h5>
      </Card.Header>
      <Card.Body>
        <Form onSubmit={handleSubmit} className="mb-3">
          <Form.Group>
            <Form.Control
              as="textarea"
              rows={3}
              placeholder="Write a comment..."
              value={newComment}
              onChange={(e) => setNewComment(e.target.value)}
            />
          </Form.Group>
          <Button type="submit" className="mt-2" disabled={loading}>
            {loading ? 'Posting...' : 'Post Comment'}
          </Button>
        </Form>

        <ListGroup variant="flush">
          {comments.map((comment) => (
            <ListGroup.Item key={comment.id}>
              <div className="d-flex justify-content-between align-items-start">
                <div className="flex-grow-1">
                  <strong>{comment.user.username}</strong>
                  <p className="mb-2">{comment.text}</p>
                  <small className="text-muted">
                    {new Date(comment.created_at).toLocaleString()}
                  </small>
                </div>
                <LikeDislikeButton
                  contentType="comment"
                  objectId={comment.id}
                  initialLikes={comment.likes_count || 0}
                  initialDislikes={comment.dislikes_count || 0}
                />
              </div>
              
              {comment.replies && comment.replies.length > 0 && (
                <div className="ms-4 mt-2">
                  {comment.replies.map((reply) => (
                    <div key={reply.id} className="border-start ps-3 mb-2">
                      <strong>{reply.user.username}</strong>
                      <p className="mb-1">{reply.text}</p>
                      <small className="text-muted">
                        {new Date(reply.created_at).toLocaleString()}
                      </small>
                    </div>
                  ))}
                </div>
              )}
            </ListGroup.Item>
          ))}
        </ListGroup>
      </Card.Body>
    </Card>
  );
};

export default CommentSection;
