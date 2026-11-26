from django.contrib import admin
from .models import Notatka, Blog, Author, Entry

admin.site.register(Notatka)
admin.site.register(Blog)
admin.site.register(Author)
admin.site.register(Entry)