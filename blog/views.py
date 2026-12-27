from django.http import Http404
from django.shortcuts import render
from .models import Author, Post


def post_list(request):
    posts = Post.objects.all().select_related("author")
    return render(request, "blog/post_list.html", {"posts": posts})


def post_detail(request, pk):
    try:
        post = Post.objects.select_related("author").prefetch_related("comments").get(pk=pk)
    except Post.DoesNotExist:
        raise Http404("Пост не знайдено")
    return render(request, "blog/post_detail.html", {"post": post})


def author_posts(request, author_id):
    try:
        author = Author.objects.get(pk=author_id)
    except Author.DoesNotExist:
        raise Http404("Автора не знайдено")
    posts = Post.objects.filter(author=author).select_related("author")
    return render(request, "blog/author_posts.html", {"author": author, "posts": posts})
