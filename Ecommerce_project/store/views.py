from django.shortcuts import render,redirect
from django.contrib.auth import login,logout,authenticate
from django.contrib import messages
from .forms import RegForm,ProfileEditForm
from .models import Product,Category,Cart,CartItem,Profile
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

# Create your views here.
def homepage(request):
	cat = Category.objects.all()
	return render(request,'home.html',{'category':cat})



# Register User
def registerUser(request):
	if request.method == 'POST':
		form = RegForm(request.POST)
		if form.is_valid():
			usr = form.save()
			Profile.objects.create(user=usr)
			Cart.objects.create(cart_user=usr)
			return redirect(loginpage)
	else:
		form = RegForm()
	return render(request,'registration.html',{'form':form})




# Login User

def loginpage(request):
	if request.method == "POST":
		username = request.POST.get('user')
		password = request.POST.get('pass')
		user = authenticate(request,username=username,password=password)
		
		if user:
			login(request,user)
			messages.success(request,'Logged in Successfully!')
			return redirect(homepage)
		else:
			messages.error(request,'Invalid Credentials')
	return render(request,'loginpage.html')


# Log-out User

def logoutpage(request):
	logout(request)
	messages.success(request,'Logged Out Successfully!')
	return redirect(homepage)


@login_required(login_url='/login/')
def profilepage(request):
	prof = Profile.objects.get(user=request.user)
	return render(request,'profilepage.html',{'prof':prof})


@login_required(login_url='/login/')
def editProfilePage(request):
	prof = Profile.objects.get(user=request.user)
	if request.method == 'POST':
		form = ProfileEditForm(request.POST,request.FILES,instance=prof)
		if form.is_valid():
			form.save()
			return redirect(profilepage)
	else:
		form = ProfileEditForm(instance=prof)
	
	return render(request,'editProfilePage.html',{'form':form})



def viewAllProducts(request):
	pro = Product.objects.all()
	return render(request,'listProducts.html',{'pro':pro})




def viewProducts(request,catName):
	pro = Product.objects.filter(productCat=catName)
	return render(request,'listProducts.html',{'pro':pro})



@login_required(login_url='/login/')
def addToCart(request,pid):
	c = Cart.objects.get(cart_user=request.user)
	p = Product.objects.get(id=pid)
	cartItem = CartItem.objects.create(cartItem_cart=c,cartItem_product=p,cartItem_qty=1)
	cartItem.save()
	messages.success(request,'Added successfully.')
	return redirect(viewCartItems)






@login_required(login_url='/login/')	
def viewCartItems(request):
	c = Cart.objects.get(cart_user=request.user)
	cartItem = CartItem.objects.filter(cartItem_cart=c)
	for i in cartItem:
		res = i.total_price()
		i.subtotal = res
		i.save()
	total = sum(item.total_price() for item in cartItem)
	return render(request,'cartpage.html',{'cartItem':cartItem,'total':total})



@login_required(login_url='/login/')
def increaseQty(request,cartItemId):
	cItem = CartItem.objects.get(id=cartItemId)
	cItem.cartItem_qty += 1
	cItem.save()
	return redirect(viewCartItems)


@login_required(login_url='/login/')
def decreaseQty(request,cartItemId):
	cItem = CartItem.objects.get(id=cartItemId)
	if cItem.cartItem_qty > 1:
		cItem.cartItem_qty -= 1
		cItem.save()
	else:
		cItem.delete()

	return redirect(viewCartItems)


@login_required(login_url='/login/')
def removeItem(request,cartItemId):
	cItem = CartItem.objects.get(id=cartItemId)
	cItem.delete()
	return redirect(viewCartItems)