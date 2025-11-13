from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.contenttypes.models import ContentType
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from .models import Like, Dislike, Follow, Comment
from .serializers import (
    LikeSerializer, DislikeSerializer, FollowSerializer,
    CommentSerializer, UserSerializer
)


class LikeViewSet(viewsets.ModelViewSet):
    """
    ViewSet for handling likes on any content type
    """
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        # Remove dislike if exists
        Dislike.objects.filter(
            user=self.request.user,
            content_type=serializer.validated_data['content_type'],
            object_id=serializer.validated_data['object_id']
        ).delete()
        
        serializer.save(user=self.request.user)

    def get_queryset(self):
        queryset = Like.objects.all()
        content_type = self.request.query_params.get('content_type')
        object_id = self.request.query_params.get('object_id')
        
        if content_type and object_id:
            queryset = queryset.filter(
                content_type__model=content_type,
                object_id=object_id
            )
        
        return queryset

    @action(detail=False, methods=['post'])
    def toggle(self, request):
        """Toggle like on an object"""
        content_type = request.data.get('content_type')
        object_id = request.data.get('object_id')
        
        if not content_type or not object_id:
            return Response(
                {'error': 'content_type and object_id are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            ct = ContentType.objects.get(model=content_type)
        except ContentType.DoesNotExist:
            return Response(
                {'error': 'Invalid content_type'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        like, created = Like.objects.get_or_create(
            user=request.user,
            content_type=ct,
            object_id=object_id
        )
        
        if not created:
            like.delete()
            return Response({'status': 'unliked'}, status=status.HTTP_200_OK)
        
        # Remove dislike if exists
        Dislike.objects.filter(
            user=request.user,
            content_type=ct,
            object_id=object_id
        ).delete()
        
        return Response(
            LikeSerializer(like).data,
            status=status.HTTP_201_CREATED
        )


class DislikeViewSet(viewsets.ModelViewSet):
    """
    ViewSet for handling dislikes on any content type
    """
    queryset = Dislike.objects.all()
    serializer_class = DislikeSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        # Remove like if exists
        Like.objects.filter(
            user=self.request.user,
            content_type=serializer.validated_data['content_type'],
            object_id=serializer.validated_data['object_id']
        ).delete()
        
        serializer.save(user=self.request.user)

    def get_queryset(self):
        queryset = Dislike.objects.all()
        content_type = self.request.query_params.get('content_type')
        object_id = self.request.query_params.get('object_id')
        
        if content_type and object_id:
            queryset = queryset.filter(
                content_type__model=content_type,
                object_id=object_id
            )
        
        return queryset

    @action(detail=False, methods=['post'])
    def toggle(self, request):
        """Toggle dislike on an object"""
        content_type = request.data.get('content_type')
        object_id = request.data.get('object_id')
        
        if not content_type or not object_id:
            return Response(
                {'error': 'content_type and object_id are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            ct = ContentType.objects.get(model=content_type)
        except ContentType.DoesNotExist:
            return Response(
                {'error': 'Invalid content_type'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        dislike, created = Dislike.objects.get_or_create(
            user=request.user,
            content_type=ct,
            object_id=object_id
        )
        
        if not created:
            dislike.delete()
            return Response({'status': 'undisliked'}, status=status.HTTP_200_OK)
        
        # Remove like if exists
        Like.objects.filter(
            user=request.user,
            content_type=ct,
            object_id=object_id
        ).delete()
        
        return Response(
            DislikeSerializer(dislike).data,
            status=status.HTTP_201_CREATED
        )


class FollowViewSet(viewsets.ModelViewSet):
    """
    ViewSet for handling user follows
    """
    queryset = Follow.objects.all()
    serializer_class = FollowSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = Follow.objects.all()
        follower = self.request.query_params.get('follower')
        following = self.request.query_params.get('following')
        
        if follower:
            queryset = queryset.filter(follower__username=follower)
        if following:
            queryset = queryset.filter(following__username=following)
        
        return queryset

    @action(detail=False, methods=['post'])
    def toggle(self, request):
        """Toggle follow on a user"""
        following_id = request.data.get('following_id')
        
        if not following_id:
            return Response(
                {'error': 'following_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            following_user = User.objects.get(id=following_id)
        except User.DoesNotExist:
            return Response(
                {'error': 'User not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        if following_user == request.user:
            return Response(
                {'error': 'Cannot follow yourself'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        follow, created = Follow.objects.get_or_create(
            follower=request.user,
            following=following_user
        )
        
        if not created:
            follow.delete()
            return Response({'status': 'unfollowed'}, status=status.HTTP_200_OK)
        
        return Response(
            FollowSerializer(follow).data,
            status=status.HTTP_201_CREATED
        )

    @action(detail=False, methods=['get'])
    def followers(self, request):
        """Get followers of a user"""
        username = request.query_params.get('username')
        if not username:
            return Response(
                {'error': 'username parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user = get_object_or_404(User, username=username)
        followers = Follow.objects.filter(following=user)
        serializer = self.get_serializer(followers, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def following(self, request):
        """Get users that a user is following"""
        username = request.query_params.get('username')
        if not username:
            return Response(
                {'error': 'username parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user = get_object_or_404(User, username=username)
        following = Follow.objects.filter(follower=user)
        serializer = self.get_serializer(following, many=True)
        return Response(serializer.data)


class CommentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for handling comments on any content type
    """
    queryset = Comment.objects.filter(is_active=True)
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_queryset(self):
        queryset = Comment.objects.filter(is_active=True)
        content_type = self.request.query_params.get('content_type')
        object_id = self.request.query_params.get('object_id')
        parent = self.request.query_params.get('parent')
        
        if content_type and object_id:
            queryset = queryset.filter(
                content_type__model=content_type,
                object_id=object_id
            )
        
        if parent:
            queryset = queryset.filter(parent_id=parent)
        else:
            # Only return top-level comments by default
            queryset = queryset.filter(parent__isnull=True)
        
        return queryset


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for user information
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user information"""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)


from rest_framework import generics
from rest_framework.permissions import AllowAny

class RegisterView(generics.CreateAPIView):
    """
    API endpoint for user registration
    """
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = UserSerializer
    
    def create(self, request, *args, **kwargs):
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        
        if User.objects.filter(username=username).exists():
            return Response(
                {'username': ['A user with that username already exists.']},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if User.objects.filter(email=email).exists():
            return Response(
                {'email': ['A user with that email already exists.']},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        
        serializer = self.get_serializer(user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
