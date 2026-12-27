# Django-блог: автори, пости та коментарі

Готовий навчальний проєкт за завданням. Python 3.12+ і Django 6.1.4, SQLite.

## Запуск

Відкрийте термінал у папці проєкту:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe manage.py seed_demo
.venv\Scripts\python.exe manage.py createsuperuser
.venv\Scripts\python.exe manage.py runserver
```

Linux/macOS: замініть `.venv\Scripts\python.exe` на `.venv/bin/python`.

Відкрийте http://127.0.0.1:8000/. Адмін-панель: http://127.0.0.1:8000/admin/.
Суперкористувач створюється вашою командою; готових паролів у репозиторії немає.
`seed_demo` необов’язкова; повторний запуск не дублює демонстраційні записи.

## Реалізовані вимоги

- `Author`: `name` (CharField), `bio` (TextField).
- `Post`: назва, зміст, дата публікації, `author` (ForeignKey).
- `__str__()` для обох моделей і коментарів.
- `published_recently()`: True для дат від поточного моменту до менш ніж семи днів тому. Рівно сім днів тому та майбутні дати повертають False.
- `/` — список постів через `all()`.
- `/posts/<id>/` — деталі посту через `get()`, автор, дата та коментарі.
- `/authors/<id>/` — автор через `get()`, його пости через `filter(author=author)`.
- Відсутні автори й пости повертають HTTP 404.
- Окремі шаблони, спільний базовий шаблон, адаптивні стилі.
- `Comment` зареєстровано в адмін-панелі; коментарі доступні також безпосередньо на сторінці редагування посту через inline.

Перелік полів Comment у тексті завдання не наведено, тому використано `post`, `name`, `text`, `created_at`. Коментарі додає адміністратор через `/admin/`, а читачі бачать їх під постом.

Міграції зберігаються в `blog/migrations/`. Базу SQLite і віртуальне оточення Git ігнорує. Для створення нових міграцій після змін моделей:

```powershell
.venv\Scripts\python.exe manage.py makemigrations
.venv\Scripts\python.exe manage.py migrate
```

## Перевірка

```powershell
.venv\Scripts\python.exe manage.py check
.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.venv\Scripts\python.exe manage.py test
```

Тести перевіряють межі семи днів і майбутні дати, список і деталі посту, фільтрацію автора, 404, порожні сторінки, екранування коментарів, реєстрацію в адмін-панелі та каскадне видалення коментарів.

Налаштування за замовчуванням призначені для локального навчального запуску. Для сервера встановіть `DJANGO_DEBUG=0`, власний `DJANGO_SECRET_KEY` та `DJANGO_ALLOWED_HOSTS` (домени через кому), а також налаштуйте HTTPS і роздачу статичних файлів.
