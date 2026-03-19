from django.db import models

#books
class Book(models.Model):
    title = models.CharField(max_length=64)
    author = models.CharField(max_length=64)
    published_year = models.IntegerField()

    def __str__(self):
        return self.title
