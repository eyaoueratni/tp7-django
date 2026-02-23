from django.contrib import admin

from crud.models import Author, BlogPost

# Register your models here.
#admin.site.register(Author)
#admin.site.register(BlogPost)

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    pass
@admin.register(BlogPost)
class AuthorAdmin(admin.ModelAdmin):
    list_display=("title","author","created_on")
    list_editable=("author",)
    list_display_links=("title",) 
    list_filter=("created_on",) 
    list_per_page=10