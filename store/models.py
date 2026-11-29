from django.db import models

# Create your models here.
class Product(models.Model):
    title=models.CharField( max_length=255)
    description=models.TextField()
    price=models.DecimalField( max_digits=6, decimal_places=2)
    inventory=models.IntegerField()
    last_update=models.DateTimeField( auto_now=True)

class Customer(models.Model):
    MEMBERSHIP_BRONZE='B'
    MEMBERSHIP_SILVER='S'
    MEMBERSHIP_GOLD='G'
    MEMBERSHIP_CHOICES=[
        (MEMBERSHIP_BRONZE,'Bronze'),
        (MEMBERSHIP_SILVER,'Silver'),
        (MEMBERSHIP_GOLD,'Gold')
    ]

    first_name=models.CharField( max_length=255)
    last_name=models.CharField( max_length=255)
    email=models.EmailField(unique=True)
    phone=models.CharField( max_length=50)
    birth_date=models.DateField(null=True)
    membership=models.CharField( max_length=1,choices=MEMBERSHIP_CHOICES,default=MEMBERSHIP_BRONZE)

class Order(models.Model):
    PAYMENTSTATUS_PENDING='P'
    PAYMENTSTATUS_COMPLETE='C'
    PAYMENTSTATUS_FAIL='F'
    PAYMENTSTATUS_CHOICES=[
        (PAYMENTSTATUS_COMPLETE,'C'),
        (PAYMENTSTATUS_PENDING,'P'),
        (PAYMENTSTATUS_FAIL,'F')
    ]

    placed_at=models.DateTimeField( auto_now=True)
    payment_status=models.CharField(max_length=1,choices=PAYMENTSTATUS_CHOICES,default=PAYMENTSTATUS_PENDING)