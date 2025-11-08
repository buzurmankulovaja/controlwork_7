from django.contrib import admin
from webapp.models import Guestbook


@admin.register(Guestbook)
class GuestbookAdmin(admin.ModelAdmin):
    list_display = ('id', 'author_name', 'author_email', 'text', 'created_at', 'updated_at')
    list_filter = ['author_email']
    search_fields = ('author_name','text', 'status')
    fields = ('author_name','author_email', 'text', 'status', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')

