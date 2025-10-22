from django.db import models
from django.contrib.auth.models import AbstractUser






class CustomUser(AbstractUser):
    USER_TYPES = (
        ("guest", "Guest"),
        ("vendor", "Vendor"),
        ("admin", "Admin"),
        ("organizer", "Organizer"),
    )
    user_type = models.CharField(max_length=20, choices=USER_TYPES, default="guest")
    Name=models.CharField(max_length=40,null=True,blank=True)
    Phone=models.CharField(max_length=40,null=True,blank=True)
    rsvp_status=models.CharField(max_length=40,null=True,blank=True)
    attendance=models.BooleanField(default=False)
    email = models.EmailField(null=True, blank=True, unique=False)


class Vendor(models.Model):
    name=models.CharField(max_length=40,null=True,blank=True)
    service_type=models.CharField(max_length=40,null=True,blank=True)
    contact=models.CharField(max_length=40,null=True,blank=True)
    cost=models.DecimalField(max_digits=10, decimal_places=2)
    event_assigned = models.CharField(max_length=100, blank=True, null=True)  


class Budget(models.Model):
    category=models.CharField(max_length=40,null=True,blank=True)
    allocated_amount=models.DecimalField(max_digits=10, decimal_places=2)
    spent_amount=models.DecimalField(max_digits=10, decimal_places=2)
    remaining_amount=models.DecimalField(max_digits=10, decimal_places=2)
    
    @property
    def remaining_amount(self):
        return self.allocated_amount - self.spent_amount


class Event_schedule(models.Model):
    title=models.CharField(max_length=40,null=True,blank=True)
    event_name=models.CharField(max_length=40,null=True,blank=True)
    date_time=models.DateTimeField(auto_now_add=True)
    location=models.CharField(max_length=40,null=True,blank=True)
    vendor_assigned=models.ForeignKey(Vendor, on_delete=models.SET_NULL, null=True, blank=True)


class Guest(models.Model):
    RSVP_CHOICES = [
        ('Confirmed', 'Confirmed'),
        ('Declined', 'Declined'),
        ('Pending', 'Pending'),
    ]

    ATTENDANCE_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    ]

    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    email = models.EmailField()
    rsvp_status = models.CharField(max_length=10, choices=RSVP_CHOICES, default='Pending')
    attendance = models.CharField(max_length=10, choices=ATTENDANCE_CHOICES, default='Absent')

    def __str__(self):
        return self.name






    def __str__(self):
        return self.username
    


# Create your models here.
