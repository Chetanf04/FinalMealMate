from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render, redirect
from .models import Customer
from .models import Restaurant
from .models import Item

def index(request):
  return render(request, 'index.html')
  
def open_signIn(request):
  return render(request, 'signIn.html')

def open_signUp(request):
  return render(request, 'signUp.html')

def signup(request):
  # return HttpResponse("Received..")
  if request.method == 'POST':
    username = request.POST.get('username')
    password = request.POST.get('password')
    email = request.POST.get('email')
    mobile = request.POST.get('mobile')
    address = request.POST.get('address')

    try:
      Customer.objects.get(username = username)
      return HttpResponse("Duplicates Username Not Allowed.")
    except:
      #Creating customer table object
      Customer.objects.create(username = username,
                            password = password,
                            email = email,
                            mobile = mobile,
                            address = address)
    
    return render(request, "signIn.html")

def signin(request):
  if request.method == 'POST':
    username = request.POST.get('username')
    password = request.POST.get('password')

    try:
      Customer.objects.get(username = username, password = password)
      # return render(request, "success.html")
      if username == "admin":
        return render(request, "admin_home.html")
      else:
        return render(request, "customer_home.html")
    
    except Customer.DoesNotExist:
      return render(request, "fail.html")

# Opens Add Restaurant Page
def open_add_restaurant(request):
    return render(request, "add_restaurant.html")

# Adds Restaurant
def add_restaurant(request):
    #return HttpResponse("Working")
    if request.method == 'POST':
        name = request.POST.get('name')
        picture = request.POST.get('picture')
        cuisine = request.POST.get('cuisine')
        rating = request.POST.get('rating')

        Restaurant.objects.create(name=name, 
                                  picture=picture, 
                                  cuisine=cuisine,
                                rating=rating)

        return redirect('show_restaurant')  
    
    return HttpResponse("Invalid request")

def show_restaurant(request):
    restaurants = Restaurant.objects.all()
    return render(request, 'show_restaurant.html', {"restaurants": restaurants})

def open_show_restaurant(request):
      restaurants = Restaurant.objects.all()
      return render(request, 'show_restaurant.html', {"restaurants": restaurants})

def open_update_restaurant(request, restaurant_id):
      restaurants = get_object_or_404(Restaurant, id=restaurant_id)
      return render(request, 'update_restaurant.html', {"restaurant": restaurants})

# Update Restaurant
def update_restaurant(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)

    if request.method == "POST":
        restaurant.name = request.POST.get("name")
        restaurant.picture = request.POST.get("picture")
        restaurant.cuisine = request.POST.get("cuisine")
        restaurant.rating = request.POST.get("rating")
        restaurant.save()

    restaurants = Restaurant.objects.all()
    return render(request, "show_restaurant.html", {"restaurants": restaurants})

def delete_restaurant(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)

    if request.method == "POST":
        restaurant.delete()
        return redirect("open_show_restaurant") #make sure this view exits.
    
def open_update_menu(request, restaurant_id):
    restaurant = Restaurant.objects.get( id=restaurant_id)
    # itemList = Item.objects.all()
    itemList = restaurant.items.all()
    return render(request, 'update_menu.html', {"itemList": itemList, "restaurant": restaurant})

#Add Menu Item
def update_menu(request,restaurant_id ):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        is_veg = request.POST.get('is_veg') == 'on'
        picture = request.POST.get('picture')

        
        Item.objects.create(
            restaurant=restaurant,
            name=name,
            description=description,
            price=price,
            is_veg=is_veg,
            picture=picture
        )
        return redirect("open_show_restaurant")

# #To view Menu
# def view_menu(request, restaurant_id, username):
#     restaurant = Restaurant.objects.get( id=restaurant_id)
#     # itemList = Item.objects.all()
#     itemList = restaurant.items.all()
#     return render(request, 'customer_menu.html', 
#                   {"itemList": itemList, "restaurant": restaurant})  
# To view Menu
def view_menu(request, restaurant_id, username):
    # Safely fetch the restaurant or return 404
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    
    # Fetch all items related to this restaurant
    itemList = restaurant.items.all()
    
    return render(request, 'customer_menu.html', {
        "itemList": itemList,
        "restaurant": restaurant,
        "username": username,
    })