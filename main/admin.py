from django.contrib import admin
from .models import Contact, Blog


# Contact Admin
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):

    list_display = [ "first_name", "last_name", "subject", "email", "created_at",]

    search_fields = [ "first_name", "last_name", "subject", "email",  ]

    list_filter = ( "created_at",   )


# Blog Admin
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):

    list_display = [ "title", "category", "author", "created_at",
    ]

    search_fields = [ "title", "category", "author", "content",  ]

    list_filter = ( "category", "created_at",
    )

    prepopulated_fields = { "slug": ("title",)
    }

    ordering = ( "-created_at",)

