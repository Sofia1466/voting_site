from django.db import models


class Poll(models.Model):
    question = models.CharField("Питання", max_length=255)
    description = models.TextField("Опис", blank=True)
    created_at = models.DateTimeField("Створено", auto_now_add=True)
    is_active = models.BooleanField("Активне опитування", default=True)

    def __str__(self):
        return self.question


class Choice(models.Model):
    poll = models.ForeignKey(Poll, verbose_name="Опитування",
                             on_delete=models.CASCADE,
                             related_name='choices')
    text = models.CharField("Варіант відповіді", max_length=255)
    votes = models.PositiveIntegerField("Кількість голосів", default=0)

    def __str__(self):
        return f"{self.text} ({self.poll})"
