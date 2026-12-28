from __future__ import annotations

from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)


class Author(models.Model):
    name = models.CharField(max_length=100)


class Tag(models.Model):
    name = models.CharField(max_length=50)


class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published = models.BooleanField(default=False)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag)


def save_update_fields_valid() -> None:
    article = Article()

    # Concrete fields accepted as list, tuple and set literals
    article.save(update_fields=["title"])
    article.save(update_fields=("title", "content"))
    article.save(update_fields={"title", "content", "published"})

    # Foreign keys accepted both by field name and by attname
    article.save(update_fields=["author", "author_id"])

    # Empty collection, None and an absent argument are all valid no-ops
    article.save(update_fields=[])
    article.save(update_fields=None)
    article.save()

    # Non-literal collections cannot be checked statically (bad name not flagged)
    fields = ["nonexistent"]
    article.save(update_fields=fields)

    # asave is checked the same way
    async def test_async_save() -> None:  # pyright: ignore[reportUnusedFunction]
        await Article().asave(update_fields=["title", "author_id"])
