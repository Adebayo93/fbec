from django.contrib import admin
from .models import Contact, Blog

# Register your models here.
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display =["first_name","last_name","subject","email","created_at" ]
    search_fields = ["first_name","last_name","subject","email","created_at" ]
    list_filter = ("created_at",)


    @admin.register(Blog)
    class BlogAdmin(admin.ModelAdmin):
        list_display = ['title', 'category','author','created_at',]
        search_fields= ['title', 'category','author','contents',]



