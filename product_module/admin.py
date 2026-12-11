from django.contrib import admin
from . import models
# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    # readonly_fields = ['slug']
    prepopulated_fields = {
        'slug':["title"]
    }

    list_display = ['title','price','is_deleted','is_active','category']
    list_filter = ['is_active','is_deleted','is_active']
    list_editable = ['is_active','is_deleted','price']
admin.site.register(models.Product,ProductAdmin)
admin.site.register(models.ProductCategory)