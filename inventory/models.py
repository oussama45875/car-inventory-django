from django.db import models

class Car(models.Model): #create table Car
    FUEL_CHOICES = [
        ('essence', 'Essence'),
        ('diesel', 'Diesel'),
        ('electrique', 'Électrique'),
        ('hybride', 'Hybride'),
    ]

    brand    = models.CharField(max_length=100)
    model    = models.CharField(max_length=100)
    year     = models.IntegerField()
    price    = models.DecimalField(max_digits=10, decimal_places=2)
    fuel     = models.CharField(max_length=20, choices=FUEL_CHOICES, default='essence')
    mileage  = models.IntegerField()

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"
