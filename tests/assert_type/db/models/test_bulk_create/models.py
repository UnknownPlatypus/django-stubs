from __future__ import annotations

from typing import Literal

from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()


class Category(models.Model):
    name = models.CharField(max_length=100)
    parent = models.ForeignKey("self", on_delete=models.CASCADE, null=True, blank=True)


class Article(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    published = models.BooleanField(default=False)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    tags = models.ManyToManyField("test_bulk_create.Tag")  # pyright: ignore[reportUnknownVariableType]


class Tag(models.Model):
    name = models.CharField(max_length=50)


def bulk_create_valid_fields() -> None:
    # Valid update_fields
    articles = [Article(title="Test")]
    Article.objects.bulk_create(articles, update_fields=["title"])
    Article.objects.bulk_create(articles, update_fields=["content"])
    Article.objects.bulk_create(articles, update_fields=["published"])

    # Valid update_fields with multiple fields
    Article.objects.bulk_create(articles, update_fields=("title", "content"))
    Article.objects.bulk_create(articles, update_fields={"title", "content", "published"})

    # Valid update_fields with foreign key field
    Article.objects.bulk_create(articles, update_fields=["author"])
    Article.objects.bulk_create(articles, update_fields=["author_id"])
    Article.objects.bulk_create(articles, update_fields=["category"])
    Article.objects.bulk_create(articles, update_fields=["category_id"])

    # Valid unique_fields
    Article.objects.bulk_create(articles, unique_fields=["id"])
    Article.objects.bulk_create(articles, unique_fields=["title"])
    Article.objects.bulk_create(articles, unique_fields=["author"])
    Article.objects.bulk_create(articles, unique_fields=["author_id"])

    # Valid unique_fields with 'pk' alias
    Article.objects.bulk_create(articles, unique_fields=["pk"])
    Article.objects.bulk_create(articles, unique_fields=("pk", "title"))

    # Valid combination of update_fields and unique_fields
    Article.objects.bulk_create(articles, update_fields=["title", "content"], unique_fields=["id"])
    Article.objects.bulk_create(articles, update_fields=["content"], unique_fields=["pk", "title"])

    # Valid on different models
    authors = [Author(name="Test")]
    Author.objects.bulk_create(authors, update_fields=["name"])
    Author.objects.bulk_create(authors, unique_fields=["id"])

    categories = [Category(name="Test")]
    Category.objects.bulk_create(categories, update_fields=["name"])
    Category.objects.bulk_create(categories, unique_fields=["pk"])

    # Variables with Literal types
    update_field: Literal["title"] = "title"
    unique_field: Literal["id"] = "id"
    Article.objects.bulk_create(articles, update_fields=[update_field], unique_fields=[unique_field])

    # Dynamic lists (no validation, passes through)
    def get_fields() -> list[str]:
        return ["title"]

    Article.objects.bulk_create(articles, update_fields=get_fields(), unique_fields=get_fields())

    # Async version
    async def test_async_bulk_create() -> None:  # pyright: ignore[reportUnusedFunction]
        articles = [Article(title="Test")]
        await Article.objects.abulk_create(articles, update_fields=["title"])
        await Article.objects.abulk_create(articles, unique_fields=["pk"])
        await Article.objects.abulk_create(articles, update_fields=["content"], unique_fields=["id"])
