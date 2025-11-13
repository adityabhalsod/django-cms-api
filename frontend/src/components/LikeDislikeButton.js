import React, { useState } from 'react';
import { Button } from 'react-bootstrap';
import { toggleLike, toggleDislike } from '../api/social';

const LikeDislikeButton = ({ contentType, objectId, initialLikes = 0, initialDislikes = 0 }) => {
  const [likes, setLikes] = useState(initialLikes);
  const [dislikes, setDislikes] = useState(initialDislikes);
  const [userLiked, setUserLiked] = useState(false);
  const [userDisliked, setUserDisliked] = useState(false);

  const handleLike = async () => {
    try {
      const response = await toggleLike(contentType, objectId);
      if (response.data.status === 'unliked') {
        setLikes(likes - 1);
        setUserLiked(false);
      } else {
        setLikes(likes + 1);
        setUserLiked(true);
        if (userDisliked) {
          setDislikes(dislikes - 1);
          setUserDisliked(false);
        }
      }
    } catch (error) {
      console.error('Error toggling like:', error);
    }
  };

  const handleDislike = async () => {
    try {
      const response = await toggleDislike(contentType, objectId);
      if (response.data.status === 'undisliked') {
        setDislikes(dislikes - 1);
        setUserDisliked(false);
      } else {
        setDislikes(dislikes + 1);
        setUserDisliked(true);
        if (userLiked) {
          setLikes(likes - 1);
          setUserLiked(false);
        }
      }
    } catch (error) {
      console.error('Error toggling dislike:', error);
    }
  };

  return (
    <div className="d-flex gap-2">
      <Button
        variant={userLiked ? 'primary' : 'outline-primary'}
        size="sm"
        onClick={handleLike}
      >
        👍 {likes}
      </Button>
      <Button
        variant={userDisliked ? 'danger' : 'outline-danger'}
        size="sm"
        onClick={handleDislike}
      >
        👎 {dislikes}
      </Button>
    </div>
  );
};

export default LikeDislikeButton;
