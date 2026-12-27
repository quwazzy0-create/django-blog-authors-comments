from django.contrib import admin
from .models import Author, Comment, Post


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    readonly_fields = ["created_at"]


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ["name"]
    search_fields = ["name", "bio"]


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "published_date", "published_recently"]
    list_filter = ["author", "published_date"]
    search_fields = ["title", "content"]
    list_select_related = ["author"]
    inlines = [CommentInline]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ["name", "post", "created_at"]
    list_filter = ["created_at"]
    search_fields = ["name", "text", "post__title"]
    readonly_fields = ["created_at"]
    list_select_related = ["post"]
