from __future__ import annotations

from typing import assert_type

from django.db import models

from django_stubs_ext.db.models import TypedModelMeta


class Publisher(models.Model):
    pass


class PublisherProxy(Publisher):
    class Meta(TypedModelMeta):
        proxy = True


class Blog(models.Model):
    publisher = models.ForeignKey(to=PublisherProxy, on_delete=models.CASCADE)


def foreign_key_to_proxy_model_accepts_first_non_proxy_model() -> None:
    Blog(publisher=Publisher())
    Blog.objects.create(publisher=Publisher())
    Blog().publisher = Publisher()  # pyright: ignore[reportAttributeAccessIssue]  # pyrefly: ignore[bad-assignment]  # ty: ignore[invalid-assignment]
    assert_type(Blog().publisher, PublisherProxy)
