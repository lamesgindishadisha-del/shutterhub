from django.contrib import admin
from .models import GearCategory, Equipment, RentalBooking

admin.site.site_header = "ShutterHub Inventory & Bookings"
admin.site.site_title = "ShutterHub Admin"

@admin.register(GearCategory)
class GearCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('brand', 'name', 'category', 'daily_rate', 'pickup_location', 'status')
    list_filter = ('status', 'category', 'pickup_location')
    search_fields = ('name', 'brand', 'key_specs')
    list_editable = ('status', 'daily_rate')

@admin.register(RentalBooking)
class RentalBookingAdmin(admin.ModelAdmin):
    list_display = ('renter_name', 'equipment', 'pickup_date', 'return_date', 'total_days', 'estimated_total', 'booking_status')
    list_filter = ('booking_status', 'pickup_date')
    search_fields = ('renter_name', 'phone_whatsapp', 'email')
    list_editable = ('booking_status',)