from django.contrib import admin
from . import models
# Register your models here.
class ContactUsAdmin(admin.ModelAdmin):
    list_display = ['title','fullname','created_date','is_read_by_admin','message']
    list_filter = ['created_date','is_read_by_admin']
    list_editable = ['is_read_by_admin']
admin.site.register(models.ContactUs, ContactUsAdmin)
# admin.site.register(models.ContactUs)
