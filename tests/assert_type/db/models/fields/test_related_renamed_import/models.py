from __future__ import annotations

from django.db import models

from tests.assert_type.db.models.fields.test_related_renamed_import_other import models as other_models


class Through(models.Model):
    mymodel = models.ForeignKey("test_related_renamed_import.MyModel", on_delete=models.CASCADE)
    other = models.ForeignKey(other_models.Other, on_delete=models.CASCADE)


class MyModel(models.Model):
    m2m_1 = models.ManyToManyField(other_models.Other, related_name="auto_through")
    m2m_2 = models.ManyToManyField(other_models.Other, related_name="custom_through", through=Through)
