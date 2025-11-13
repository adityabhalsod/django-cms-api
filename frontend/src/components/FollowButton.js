import React, { useState } from 'react';
import { Button } from 'react-bootstrap';
import { toggleFollow } from '../api/social';

const FollowButton = ({ userId, userName, initialFollowing = false }) => {
  const [isFollowing, setIsFollowing] = useState(initialFollowing);
  const [loading, setLoading] = useState(false);

  const handleFollow = async () => {
    setLoading(true);
    try {
      const response = await toggleFollow(userId);
      if (response.data.status === 'unfollowed') {
        setIsFollowing(false);
      } else {
        setIsFollowing(true);
      }
    } catch (error) {
      console.error('Error toggling follow:', error);
    }
    setLoading(false);
  };

  return (
    <Button
      variant={isFollowing ? 'outline-primary' : 'primary'}
      size="sm"
      onClick={handleFollow}
      disabled={loading}
    >
      {loading ? 'Loading...' : isFollowing ? 'Unfollow' : 'Follow'} {userName}
    </Button>
  );
};

export default FollowButton;
