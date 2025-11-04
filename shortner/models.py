from django.db import models
from django.contrib.auth.models import User

class URL(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    long_url = models.URLField()
    short_code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return f"{self.short_code} -> {self.long_url}"
