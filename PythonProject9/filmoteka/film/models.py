from django.db import models

class Film(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    director = models.CharField(max_length=100, verbose_name="Режиссер")
    genre = models.CharField(max_length=50, verbose_name="Жанр")
    year = models.IntegerField(verbose_name="Год выхода")
    rating = models.FloatField(verbose_name="Рейтинг")
    duration = models.IntegerField(verbose_name="Длительность (мин)")

    def __str__(self):
        return self.title
