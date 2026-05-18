from django.contrib import admin
from .models import Property


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'location', 'property_type', 'owner', 'is_available', 'created_at')
    list_filter = ('property_type', 'is_available', 'created_at')
    search_fields = ('title', 'location')
    list_editable = ('price', 'is_available')

    def save_model(self, request, obj, form, change):
        if not change:  # if creating new
            obj.owner = request.user
        super().save_model(request, obj, form, change)
