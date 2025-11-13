from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Like, Dislike, Follow, Comment


class UserSerializer(serializers.ModelSerializer):
    followers_count = serializers.SerializerMethodField()
    following_count = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "followers_count",
            "following_count",
        ]
        read_only_fields = ["id"]

    def get_followers_count(self, obj):
        return obj.followers.count()

    def get_following_count(self, obj):
        return obj.following.count()


class LikeSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Like
        fields = ["id", "user", "content_type", "object_id", "created_at"]
        read_only_fields = ["id", "user", "created_at"]


class DislikeSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Dislike
        fields = ["id", "user", "content_type", "object_id", "created_at"]
        read_only_fields = ["id", "user", "created_at"]


class FollowSerializer(serializers.ModelSerializer):
    follower = UserSerializer(read_only=True)
    following = UserSerializer(read_only=True)

    class Meta:
        model = Follow
        fields = ["id", "follower", "following", "created_at"]
        read_only_fields = ["id", "follower", "created_at"]


class CommentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    replies = serializers.SerializerMethodField()
    likes_count = serializers.ReadOnlyField()
    dislikes_count = serializers.ReadOnlyField()

    class Meta:
        model = Comment
        fields = [
            "id",
            "user",
            "content_type",
            "object_id",
            "text",
            "parent",
            "created_at",
            "updated_at",
            "is_active",
            "replies",
            "likes_count",
            "dislikes_count",
        ]
        read_only_fields = ["id", "user", "created_at", "updated_at"]

    def get_replies(self, obj):
        if obj.replies.exists():
            return CommentSerializer(obj.replies.filter(is_active=True), many=True).data
        return []
