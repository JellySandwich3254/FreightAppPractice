from django.db import models

# Create your models here.
class Driver(models.Model):
    name=models.CharField(max_length=100)
    phone_number=models.CharField(max_length=15)
    license_number=models.CharField(max_length=50)
    status=models.CharField(max_length=20,choices=[('available','Available'),('on_trip','On_Trip'),('off_duty','Off_Duty'),],default='available')
    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
class Shipment(models.Model):
    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL,null=True, blank=True)
    origin = models.CharField(max_length=255)
    destination=models.CharField(max_length=255)
    cargo_type=models.CharField(max_length=100)
    weight=models.DecimalField(max_digits=10,decimal_places=2)
    status=models.CharField(max_length=20,choices=[
        ('pending','Pending'),
        ('in_transit','In Transit'),
        ('delivered','Delivered')], default='pending')
    
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Shipment {self.id} -- {self.origin} to {self.destination}"
