import api from './axios';

// Like APIs
export const toggleLike = (contentType, objectId) => {
  return api.post('/api/social/likes/toggle/', { content_type: contentType, object_id: objectId });
};

export const getLikes = (contentType, objectId) => {
  return api.get('/api/social/likes/', { params: { content_type: contentType, object_id: objectId } });
};

// Dislike APIs
export const toggleDislike = (contentType, objectId) => {
  return api.post('/api/social/dislikes/toggle/', { content_type: contentType, object_id: objectId });
};

export const getDislikes = (contentType, objectId) => {
  return api.get('/api/social/dislikes/', { params: { content_type: contentType, object_id: objectId } });
};

// Follow APIs
export const toggleFollow = (followingId) => {
  return api.post('/api/social/follows/toggle/', { following_id: followingId });
};

export const getFollowers = (username) => {
  return api.get('/api/social/follows/followers/', { params: { username } });
};

export const getFollowing = (username) => {
  return api.get('/api/social/follows/following/', { params: { username } });
};

// Comment APIs
export const getComments = (contentType, objectId) => {
  return api.get('/api/social/comments/', { params: { content_type: contentType, object_id: objectId } });
};

export const createComment = (data) => {
  return api.post('/api/social/comments/', data);
};

export const updateComment = (id, data) => {
  return api.patch(`/api/social/comments/${id}/`, data);
};

export const deleteComment = (id) => {
  return api.delete(`/api/social/comments/${id}/`);
};

// User APIs
export const getCurrentUser = () => {
  return api.get('/api/social/users/me/');
};

export const getUser = (id) => {
  return api.get(`/api/social/users/${id}/`);
};

// Contact Form API
export const submitContactForm = (data) => {
  return api.post('/api/contact/', data);
};

// Auth APIs
export const login = (username, password) => {
  return api.post('/api/token/', { username, password });
};

export const register = (data) => {
  return api.post('/api/register/', data);
};
