from django.db import models
from django.contrib.auth.models import User
# Create your models here.

# Profile Model
# --------------

class Profile(models.Model):
	user = models.OneToOneField(User,on_delete=models.CASCADE)
	bio = models.TextField(blank=True)
	phone = models.IntegerField(null=True)
	email = models.EmailField(null=True)
	profile_pic = models.ImageField(upload_to='profile')

	def __str__(self):
		return f'{self.user.username}_Profile'
	





# Category Model
# ---------------

class Category(models.Model):
	category_name = models.CharField(max_length=50,primary_key=True)
	category_image = models.ImageField(upload_to='category')

	def __str__(self):
		return self.category_name

# Product Model
# --------------

class Product(models.Model):
	productName = models.CharField(max_length=50)
	productPrice = models.IntegerField()
	productDesc = models.TextField(blank=True)
	productImage = models.ImageField(upload_to='product')
	productCat = models.ForeignKey(Category,on_delete=models.CASCADE)

	def __str__(self):
		return self.productName

# Cart Model
# ----------------

class Cart(models.Model):
	cart_user = models.OneToOneField(User,on_delete=models.CASCADE)
	cart_created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f'{self.cart_user.username}_Cart'
	
# CartItem Model
# -----------------

class CartItem(models.Model):
	cartItem_cart =models.ForeignKey(Cart,on_delete=models.CASCADE)
	cartItem_product = models.ForeignKey(Product,on_delete=models.CASCADE)
	cartItem_qty = models.IntegerField(default=1)
	subtotal = models.IntegerField(default=0,null=True)

	def total_price(self):
		return self.cartItem_product.productPrice * self.cartItem_qty
	