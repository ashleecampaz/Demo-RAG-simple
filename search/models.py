from django.db import models

class Document(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    source = models.CharField(max_length=255)  # ruta archivo
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title