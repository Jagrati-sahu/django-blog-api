from django.contrib import admin
from .models import BlogPost

class BlogPostAdmin(admin.ModelAdmin):
    list_display=('id','title','slug',)
admin.site.register(BlogPost, BlogPostAdmin)
