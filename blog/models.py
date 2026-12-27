from datetime import timedelta
from django.db import models
from django.utils import timezone


class Author(models.Model):
    name = models.CharField("Ім’я", max_length=200)
    bio = models.TextField("Біографія", blank=True)

    class Meta:
        ordering = ["name", "pk"]
        verbose_name = "Автор"
        verbose_name_plural = "Автори"

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField("Назва", max_length=250)
    content = models.TextField("Зміст")
    published_date = models.DateTimeField("Дата публікації", default=timezone.now)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="posts", verbose_name="Автор")

    class Meta:
        ordering = ["-published_date", "-pk"]
        verbose_name = "Пост"
        verbose_name_plural = "Пости"

    def __str__(self):
        return self.title

    def published_recently(self):
        now = timezone.now()
        return now - timedelta(days=7) < self.published_date <= now


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments", verbose_name="Пост")
    name = models.CharField("Ім’я", max_length=100)
    text = models.TextField("Коментар")
    created_at = models.DateTimeField("Дата створення", auto_now_add=True)

    class Meta:
        ordering = ["created_at", "pk"]
        verbose_name = "Коментар"
        verbose_name_plural = "Коментарі"

    def __str__(self):
        return f"{self.name}: {self.text[:50]}"
