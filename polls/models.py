import datetime
from django.contrib import admin

from django.db import models
from django.utils import timezone


class Question(models.Model):
    que_text = models.CharField(max_length = 200)
    pub_date = models.DateTimeField("date published")

    def __str__(self):
        return self.que_text

    @admin.display(
        boolean=True,
        ordering="pub_date",
        description="Published recently?",
    )

    def was_published_recently(self):
        now = timezone.now()
        return now - datetime.timedelta(days=1) <= self.pub_date <= now

    def spice_level(self):
        choices = self.choice_set.all()
        total = sum(choice.votes for choice in choices)

        if total == 0:
            return "no votes yet"

        top = max(choice.votes for choice in choices)
        share = top / total

        if share >= 0.8:
            return "everyone agrees, mehhhh"
        elif share >= 0.6:
            return "we getting heated"
        else:
            return "ahhhh, very spicy!!"


class Choice(models.Model):
    que = models.ForeignKey(Question, on_delete = models.CASCADE)
    choice_text = models.CharField(max_length = 200)
    votes = models.IntegerField(default = 0)

    def __str__(self):
        return self.choice_text
