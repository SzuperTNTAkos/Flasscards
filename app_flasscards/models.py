from django.contrib.admin.utils import model_ngettext
from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Deck(models.Model):

    author_id = models.ForeignKey(User, on_delete=models.CASCADE, related_name="owns_deck")
    visibility = models.TextField()
    creation_date = models.DateField(auto_now=True)
    native_lang = models.ForeignKey(Language, on_delete=models.DO_NOTHING, related_name="")
    foreign_lang = models.TextField()

    class Meta:
        verbose_name = "Deck"
        verbose_name_plural = "Decks"

    def __str__(self):
        return self.name

class Flasscard(models.Model):

    deck_id = models.ForeignKey(Deck, on_delete=models.CASCADE, related_name='in_deck')
    native_text = models.TextField()
    foreign_text = models.TextField()
    imgage = models.ImageField(blank=True)

    class Meta:
        verbose_name = "Flasscard"
        verbose_name_plural = "Flasscards"

    def __str__(self):
        return self.name

class Language(models.Model):

    name = models.TextField()

    class Meta:
        verbose_name = _("Language")
        verbose_name_plural = _("Languages")

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("Language_detail", kwargs={"pk": self.pk})
