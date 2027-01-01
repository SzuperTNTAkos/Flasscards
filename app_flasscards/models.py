from django.contrib.admin.utils import model_ngettext
from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Language(models.Model):

    name = models.TextField()

    class Meta:
        verbose_name = "Language"
        verbose_name_plural = "Languages"

    def __str__(self):
        return self.name

class Deck(models.Model):

    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="owns_deck")
    name = models.TextField()
    visibility = models.TextField()
    creation_date = models.DateField(auto_now=True)
    native_lang = models.ForeignKey(Language, on_delete=models.DO_NOTHING, related_name="native_lang")
    foreign_lang = models.ForeignKey(Language, on_delete=models.DO_NOTHING, related_name="foreign_lang")

    class Meta:
        verbose_name = "Deck"
        verbose_name_plural = "Decks"

    def __str__(self):
        return self.name

class Flasscard(models.Model):

    deck = models.ForeignKey(Deck, on_delete=models.CASCADE, related_name='in_deck')
    native_text = models.TextField()
    foreign_text = models.TextField()
    imgage = models.ImageField(blank=True)

    class Meta:
        verbose_name = "Flasscard"
        verbose_name_plural = "Flasscards"

    def __str__(self):
        return self.native_text

class History(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    deck = models.ForeignKey(Deck, on_delete=models.DO_NOTHING)
    last_visit = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "History"
        verbose_name_plural = "Histories"

    def __str__(self):
        return self.deck.name

