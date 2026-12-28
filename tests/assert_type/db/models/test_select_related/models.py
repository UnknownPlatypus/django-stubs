from __future__ import annotations

from django.db import models


class Category(models.Model):
    parent = models.ForeignKey("self", on_delete=models.CASCADE, null=True, blank=True)


class Author(models.Model):
    pass


class AuthorProfile(models.Model):
    author = models.OneToOneField(Author, on_delete=models.CASCADE, related_name="profile")


class Blog(models.Model):
    owner = models.ForeignKey(Author, on_delete=models.CASCADE)


class Article(models.Model):
    title = models.CharField(max_length=200)  # Keep for testing non-relation field
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)


class Post(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)


def select_related_valid_lookups() -> None:
    # Valid forward relations
    Article.objects.select_related("author")
    Article.objects.select_related("category")

    # Valid reverse relations (unique=True)
    Author.objects.select_related("profile")

    # Valid chained lookups
    Article.objects.select_related("author__profile")
    Article.objects.select_related("category__parent")
    Post.objects.select_related("blog__owner")
    Post.objects.select_related("category__parent__parent")

    # Multiple valid lookups
    Article.objects.select_related("author", "category")
    Article.objects.select_related("author__profile", "category")

    # Self-referential relationships
    Category.objects.select_related("parent")
    Category.objects.select_related("parent__parent")

    # Variables containing strings
    author_lookup = "aaa"
    Article.objects.select_related(author_lookup)

    # Dynamic lookups (should not be validated)
    def get_lookup() -> str:
        return "author"

    Article.objects.select_related(get_lookup())

    # Chaining select_related calls
    qs1 = Article.objects.select_related("author")
    qs1.select_related("category")
    Article.objects.select_related("author").select_related("category")
