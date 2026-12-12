from django.db import models

class GearCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Equipment(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('rented', 'Rented Out'),
        ('maintenance', 'In Maintenance'),
    ]
    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=100)
    category = models.ForeignKey(GearCategory, on_delete=models.CASCADE, related_name='equipment')
    pickup_location = models.CharField(max_length=150)
    daily_rate = models.DecimalField(max_digits=8, decimal_places=2)
    security_deposit = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    key_specs = models.CharField(max_length=255, help_text="e.g., 24.1MP | 4K 60fps | EF Mount")
    whats_included = models.TextField(help_text="Comma-separated items: Camera body, 2 batteries, charger, bag")
    description = models.TextField()
    image = models.ImageField(upload_to='gear/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.brand} {self.name} (${self.daily_rate}/day)"

class RentalBooking(models.Model):
    BOOKING_STATUS = [
        ('pending', 'Pending Approval'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Returned / Completed'),
        ('cancelled', 'Cancelled'),
    ]
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name='bookings')
    renter_name = models.CharField(max_length=150)
    phone_whatsapp = models.CharField(max_length=30)
    email = models.EmailField()
    pickup_date = models.DateField()
    return_date = models.DateField()
    project_notes = models.TextField(blank=True)
    booking_status = models.CharField(max_length=20, choices=BOOKING_STATUS, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_days(self):
        days = (self.return_date - self.pickup_date).days
        return max(days, 1)

    @property
    def estimated_total(self):
        return self.total_days * self.equipment.daily_rate

    def __str__(self):
        return f"{self.renter_name} - {self.equipment.name}"