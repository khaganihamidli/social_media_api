from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Post, Comment
from .serializers import PostSerializer, CommentSerializer

from drf_yasg.utils import swagger_auto_schema




class PostListAPIView(APIView):
    @swagger_auto_schema(
        operation_summary="List all posts",
        responses={200: PostSerializer(many=True)}
    )
    def get(self, request):
        posts = Post.objects.all()
        serializer = PostSerializer(posts, many=True)
        return Response(serializer.data)


class PostCreateAPIView(APIView):
    @swagger_auto_schema(
        operation_summary="Create a new post",
        request_body=PostSerializer,
        responses={201: PostSerializer}
    )
    def post(self, request):
        serializer = PostSerializer(data = request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        
        return Response(
            {
                "error": "Bad request",
            }  # or serializer.errors
            , status = status.HTTP_400_BAD_REQUEST)


class PostPreviewAPIView(APIView):
    @swagger_auto_schema(
        operation_summary="Preview published posts",
        responses={200: PostSerializer(many=True)}
    )
    def get(self, request):
        posts = Post.objects.filter(is_published = True)
        serializer = PostSerializer(posts, many = True)
        return Response(serializer.data)


class PostDetailAPIView(APIView):
    @swagger_auto_schema(
        operation_summary="Retrieve a single post by ID",
        responses={200: PostSerializer, 404: 'Not found'}
    )
    def get(self, request, id):
        post = get_object_or_404(Post, id = id)
        serializer = PostSerializer(post)
        return Response(serializer.data)


class CommentDetailAPIView(APIView):
    @swagger_auto_schema(
        operation_summary="Retrieve a single comment by ID",
        responses={200: CommentSerializer, 404: 'Not found'}
    )
    def get(self, request, id):
        comment = get_object_or_404(Comment, id = id)
        serializer = CommentSerializer(comment)
        return Response(serializer.data)
