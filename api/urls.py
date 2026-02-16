from django.urls import path
from .views import (
                    PostListAPIView,
                    PostCreateAPIView,
                    PostPreviewAPIView,
                    PostDetailAPIView,
                    CommentDetailAPIView
                    )

urlpatterns = [
    # posts
    path("posts/", PostListAPIView.as_view()),
    path("posts/create/", PostCreateAPIView.as_view()),
    path("posts/preview/", PostPreviewAPIView.as_view()),
    path("posts/<int:id>/", PostDetailAPIView.as_view()),

    # comments
    path("comments/<int:id>/", CommentDetailAPIView.as_view()),
]
