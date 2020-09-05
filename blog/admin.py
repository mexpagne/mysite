from django.contrib import admin
from .models import Post, Comment, Airtime


class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'cover', 'status', 'created_on')
    list_filter = ("status",)
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}


admin.site.register(Post, PostAdmin)
admin.site.register(Airtime)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'body', 'post', 'created_on', 'approved_comment')
    list_filter = ('approved_comment', 'created_on')
    search_fields = ('name', 'email', 'body')
 #   actions = ['approve_comments']

# def approve_comments(self, request, queryset):
#        queryset.update(active=True)
