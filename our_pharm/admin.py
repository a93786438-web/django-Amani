from django.contrib import admin

# Register your models here.

from .models import Medicine

@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'stock','price', 'quantity', 'expiry_date', 'created_at', 'updated_at')
    search_fields = ('name', 'category')
    list_filter = ('category', 'expiry_date')
    