from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from .views import *

urlpatterns = [
	path('',homepage,name='home'),
	path('register/',registerUser,name='register'),
	path('login/',loginpage,name='login'),
	path('logout/',logoutpage,name='logout'),
	path('profile/',profilepage,name='profile'),
	path('editProfile/',editProfilePage,name='editProfilePage'),
	path('viewProducts/<str:catName>',viewProducts,name='viewProducts'),
	path('viewAllProducts/',viewAllProducts,name='viewAllProducts'),
	path('addToCart/<int:pid>',addToCart,name='addToCart'),
	path('viewCartItems',viewCartItems,name='viewCartItems'),
	path('increaseQty/<int:cartItemId>',increaseQty,name='increaseQty'),
	path('decreaseQty/<int:cartItemId>',decreaseQty,name='decreaseQty'),
	path('removeItem/<int:cartItemId>',removeItem,name='removeItem')
	
]

urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)