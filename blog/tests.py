from datetime import timedelta
from unittest.mock import patch
from django.contrib import admin
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .admin import CommentInline
from .models import Author, Comment, Post


class BlogTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author = Author.objects.create(name="Олена", bio="Авторка історій.")
        cls.other = Author.objects.create(name="Тарас")
        cls.post = Post.objects.create(title="Перший пост", content="Текст першого посту", author=cls.author)
        cls.other_post = Post.objects.create(title="Інший пост", content="Інша історія", author=cls.other)
        cls.comment = Comment.objects.create(post=cls.post, name="Читач", text="Цікавий допис!")

    def test_model_strings(self):
        self.assertEqual(str(self.author), "Олена")
        self.assertEqual(str(self.post), "Перший пост")
        self.assertIn("Читач", str(self.comment))

    def test_published_recently_boundaries(self):
        now = timezone.now()
        with patch("blog.models.timezone.now", return_value=now):
            for date, expected in [
                (now, True),
                (now - timedelta(days=7) + timedelta(microseconds=1), True),
                (now - timedelta(days=7), False),
                (now - timedelta(days=8), False),
                (now + timedelta(seconds=1), False),
            ]:
                with self.subTest(date=date):
                    self.post.published_date = date
                    self.assertEqual(self.post.published_recently(), expected)

    def test_list_shows_all_posts(self):
        response = self.client.get(reverse("blog:post_list"))
        self.assertContains(response, self.post.title)
        self.assertContains(response, self.other_post.title)

    def test_detail_shows_post_author_date_and_only_own_comments(self):
        Comment.objects.create(post=self.other_post, name="Інший", text="Чужий коментар")
        response = self.client.get(reverse("blog:post_detail", args=[self.post.pk]))
        for text in [self.post.title, self.post.content, self.author.name, self.comment.text]:
            self.assertContains(response, text)
        self.assertEqual(response.context["post"].published_date, self.post.published_date)
        self.assertNotContains(response, "Чужий коментар")

    def test_author_page_filters_posts(self):
        response = self.client.get(reverse("blog:author_posts", args=[self.author.pk]))
        self.assertContains(response, self.author.bio)
        self.assertContains(response, self.post.title)
        self.assertNotContains(response, self.other_post.title)
        self.assertQuerySetEqual(response.context["posts"], [self.post])

    def test_missing_objects_return_404(self):
        for name in ["post_detail", "author_posts"]:
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(f"blog:{name}", args=[99999])).status_code, 404)

    def test_empty_states(self):
        empty_author = Author.objects.create(name="Новий автор")
        self.assertContains(self.client.get(reverse("blog:author_posts", args=[empty_author.pk])), "ще не має публікацій")
        self.assertContains(self.client.get(reverse("blog:post_detail", args=[self.other_post.pk])), "Коментарів поки немає")
        Post.objects.all().delete()
        self.assertContains(self.client.get(reverse("blog:post_list")), "Публікацій поки немає")

    def test_comment_content_is_escaped(self):
        self.comment.text = '<script>alert("x")</script>'
        self.comment.save()
        response = self.client.get(reverse("blog:post_detail", args=[self.post.pk]))
        self.assertContains(response, "&lt;script&gt;")
        self.assertNotContains(response, "<script>")

    def test_admin_registration_and_inline(self):
        for model in [Author, Post, Comment]:
            self.assertIn(model, admin.site._registry)
        self.assertIn(CommentInline, admin.site._registry[Post].inlines)

    def test_deleting_post_removes_comments(self):
        comment_pk = self.comment.pk
        self.post.delete()
        self.assertFalse(Comment.objects.filter(pk=comment_pk).exists())
