from django.contrib import admin

from .models import Post, Comment

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author_name", "is_published", "created_at", "updated_at")
    search_fields = ("title", "content", "author_name")
    list_filter = ("is_published", "created_at")
    readonly_fields = ("created_at", "updated_at",)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("post", "author_name", "content", "created_at")
    search_fields = ("content", "author_name")
    list_filter = ("created_at",)
    readonly_fields = ("created_at", "updated_at")