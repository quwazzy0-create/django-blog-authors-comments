from django.core.management.base import BaseCommand
from blog.models import Author, Comment, Post


class Command(BaseCommand):
    help = "Створює демонстраційні записи; повторний запуск не дублює їх."

    def handle(self, *args, **options):
        author, _ = Author.objects.get_or_create(name="Олена Коваль", defaults={"bio": "Пишу про навчання, програмування та маленькі відкриття."})
        other, _ = Author.objects.get_or_create(name="Тарас Мельник", defaults={"bio": "Вивчаю Python і ділюся досвідом."})
        post, _ = Post.objects.get_or_create(author=author, title="Мій перший Django-блог", defaults={"content": "Сьогодні ми створили блог із авторами та коментарями.\n\nDjango ORM допомагає зручно працювати з даними: отримувати всі пости, знаходити конкретний запис і фільтрувати публікації автора."})
        Post.objects.get_or_create(author=other, title="Навчання крок за кроком", defaults={"content": "Невеликі практичні проєкти допомагають краще зрозуміти Python.\n\nНаступний крок — додати нові історії через адмін-панель."})
        Comment.objects.get_or_create(post=post, name="Читач", text="Чудовий початок! Чекаю на нові публікації.")
        self.stdout.write(self.style.SUCCESS("Демонстраційні дані готові."))
