from __future__ import annotations

from typing import assert_type

from django.db import models


class Article(models.Model):
    status = models.CharField(max_length=1, choices=[("D", "Draft"), ("P", "Published")])
    visibility = models.CharField(name="access", max_length=1, choices=[("P", "Public"), ("R", "Private")])
    published = models.DateField()
    updated = models.DateTimeField()
    reviewed = models.DateField(null=True)


class NewsArticle(Article):
    pass


# pyright has no Django support: https://github.com/typeddjango/django-stubs/issues/579.
# pyrefly has no date navigation methods: https://github.com/pyrefly-org/pyrefly/issues/1788.


def get_display_for_fields_with_choices(article: Article) -> None:
    assert_type(article.get_status_display(), str)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]
    article.get_published_display()  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]  # ty: ignore[missing-attribute]


def get_display_is_not_named_after_the_assignment_name(article: Article) -> None:
    # pyrefly names it after the assignment: https://github.com/pyrefly-org/pyrefly/issues/5901
    assert_type(article.get_access_display(), str)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]
    article.get_visibility_display()  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # ty: ignore[missing-attribute]


def get_next_and_previous_by_for_non_null_date_fields(article: Article) -> None:
    assert_type(article.get_next_by_published(), Article)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]
    assert_type(article.get_previous_by_published(), Article)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]
    assert_type(article.get_next_by_updated(), Article)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]
    assert_type(article.get_previous_by_updated(), Article)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]
    assert_type(article.get_next_by_published(published__year=2026), Article)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]
    article.get_next_by_reviewed()  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]
    article.get_previous_by_reviewed()  # type: ignore[attr-defined]  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[missing-attribute]


def get_next_and_previous_by_return_the_receiver_type(news: NewsArticle) -> None:
    assert_type(news.get_next_by_published(), NewsArticle)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]
    assert_type(news.get_previous_by_published(), NewsArticle)  # pyright: ignore[reportAssertTypeFailure, reportAttributeAccessIssue, reportUnknownMemberType]  # pyrefly: ignore[assert-type, missing-attribute]
    assert_type(Article.get_next_by_published(news), NewsArticle)  # pyright: ignore[reportAssertTypeFailure, reportArgumentType, reportCallIssue]  # pyrefly: ignore[assert-type, bad-argument-type, not-callable]
    assert_type(Article.get_previous_by_published(news), NewsArticle)  # pyright: ignore[reportAssertTypeFailure, reportArgumentType, reportCallIssue]  # pyrefly: ignore[assert-type, bad-argument-type, not-callable]
