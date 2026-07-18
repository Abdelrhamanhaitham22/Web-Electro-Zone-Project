from django.contrib import admin
from .models import Post, ContactMessage, Comment

admin.site.register(Post)
admin.site.register(ContactMessage)
admin.site.register(Comment)

