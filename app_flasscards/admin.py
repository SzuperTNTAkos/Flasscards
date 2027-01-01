from app_flasscards.models import Language, Deck, Flasscard, History
from django.contrib import admin

# Register your models here.

admin.site.register(Language)
admin.site.register(Deck)
admin.site.register(Flasscard)
admin.site.register(History)