from django import forms
from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey



# Create your models here.





class Promotion(models.Model):
    description = models.CharField(max_length=255)
    discount = models.FloatField()



class Collection(models.Model):
        title = models.CharField(max_length=255)
        featured_product = models.ForeignKey(
        'Product',                          
        on_delete=models.SET_NULL,
        null=True,
        related_name='+',  # ✅ disables reverse relation
    )

        def __str__(self):
            return self.title
        

class Product(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    inventory = models.IntegerField()
    last_updated = models.DateTimeField(auto_now_add=True)
    collection = models.ForeignKey(Collection, on_delete=models.PROTECT)
    promotions = models.ManyToManyField(Promotion)
    image = models.ImageField(upload_to='products/', null=True, blank=True)


    def __str__(self):
        return f'name is {self.name} and price is {self.price}'



class Customer(models.Model):
    membership_Bronze = 'B'
    membership_Silver = 'S'
    membership_Gold = 'G'
    
    membership_choices = [
        (membership_Bronze, 'Bronze'),
        (membership_Silver, 'Silver'),
        (membership_Gold, 'Gold'),  
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    birthdate = models.DateField(blank=True, null=True)
    membership = models.CharField(max_length=1,choices = membership_choices,default=membership_Bronze)

    

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    


class Order(models.Model):
        PENDING = 'P'
        COMPLETE = 'C' 
        FAILED = 'F'

        Payment_status_choice = [
            (PENDING, 'Pending'),
            (COMPLETE, 'Complete'),
            (FAILED, 'Failed'),    

        ]


        placed_at = models.DateTimeField(auto_now_add=True)
        payment_status = models.CharField(max_length=1, choices=Payment_status_choice, default=PENDING)
        customer = models.ForeignKey(Customer, on_delete=models.PROTECT)




class Address(models.Model):
        street = models.CharField(max_length=255)
        city = models.CharField(max_length=100)
        zip_code = models.CharField(max_length=20)
        customer = models.OneToOneField(Customer, on_delete=models.CASCADE, primary_key=True)

        def __str__(self):
            return f"{self.street}, {self.city}, {self.zip_code}"


class OrderItem(models.Model):
        order = models.ForeignKey(Order, on_delete=models.PROTECT)
        product = models.ForeignKey(Product, on_delete=models.PROTECT)
        quantity = models.PositiveSmallIntegerField()
        unit_price = models.DecimalField(max_digits=10, decimal_places=2)

        def __str__(self):
            return f"Order ID: {self.order.id} - Product: {self.product.name} - Quantity: {self.quantity}"




class Cart(models.Model):
        created_at = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return f"Cart ID: {self.id} - Created At: {self.created_at}"




class CartItem(models.Model):
        cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
        product = models.ForeignKey(Product, on_delete=models.CASCADE)
        quantity = models.PositiveSmallIntegerField()

        def __str__(self):
            return f"Cart ID: {self.cart.id} - Product: {self.product.name} - Quantity: {self.quantity}"



class LikedItems(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')

    def __str__(self):
        return f"{self.user} liked {self.content_object}"