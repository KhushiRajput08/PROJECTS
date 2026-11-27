from django.contrib import admin

from .models import PostComment, Post, AdminData, User

# Register your models here.


admin.site.register(PostComment)
admin.site.register(Post)
admin.site.register(User)
admin.site.register(AdminData)