from __future__ import annotations

from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    parent = models.ForeignKey("self", on_delete=models.CASCADE, null=True, blank=True)


class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()


class Tag(models.Model):
    name = models.CharField(max_length=50)


class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published = models.BooleanField(default=False)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag)


def bulk_update_valid_fields() -> None:
    # Valid single field updates
    articles = Article.objects.all()
    Article.objects.bulk_update(articles, ["title"])
    Article.objects.bulk_update(articles, ["content"])
    Article.objects.bulk_update(articles, ["published"])

    # Valid multiple field updates
    Article.objects.bulk_update(articles, ("title", "content"))
    Article.objects.bulk_update(articles, {"title", "content", "published"})

    # Valid foreign key field updates (by field name and attname)
    Article.objects.bulk_update(articles, ["author"])
    Article.objects.bulk_update(articles, ["author_id"])
    Article.objects.bulk_update(articles, ["category"])
    Article.objects.bulk_update(articles, ["category_id"])

    # Valid updates on different models
    authors = Author.objects.all()
    Author.objects.bulk_update(authors, ["name"])
    Author.objects.bulk_update(authors, ["email"])

    categories = Category.objects.all()
    Category.objects.bulk_update(categories, ["name"])
    Category.objects.bulk_update(categories, ["parent"])
    Category.objects.bulk_update(categories, ["parent_id"])

    # Variables containing field names
    field_name = "title"
    Article.objects.bulk_update(articles, [field_name])

    # Dynamic field lists
    def get_fields() -> list[str]:
        return ["title"]

    Article.objects.bulk_update(articles, get_fields())

    async def test_async_bulk_update() -> None:  # pyright: ignore[reportUnusedFunction]
        # Valid single field updates
        articles = Article.objects.all()
        await Article.objects.abulk_update(articles, {"published"})

        # Valid multiple field updates
        await Article.objects.abulk_update(articles, ("title", "content", "published"))

        # Valid foreign key field updates (by field name and attname)
        await Article.objects.abulk_update(articles, ["category_id"])

        # Valid updates on different models
        authors = Author.objects.all()
        await Author.objects.abulk_update(authors, ["email"])

        categories = Category.objects.all()
        await Category.objects.abulk_update(categories, ["parent_id"])

        # Variables containing field names
        field_name = "title"
        await Article.objects.abulk_update(articles, [field_name])

        # Dynamic field lists
        def get_fields() -> list[str]:
            return ["title"]

        await Article.objects.abulk_update(articles, get_fields())
