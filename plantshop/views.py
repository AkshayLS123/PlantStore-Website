from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.urls import reverse
from decimal import Decimal
from .models import UserApp,Items,CartItem,Order
from django.db.models import Q
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.contrib.auth.decorators import login_required


# Create your views here.

    
def Login(request):
    if request.method=="GET":
        return render(request,'login.html')
    elif request.method=="POST":
        u_username=request.POST.get("username")
        u_password=request.POST.get("password")
        user=UserApp.objects.filter(username=u_username).first()
        if user:
            if user.password==u_password:
                items=Items.objects.all()
                return render(request,'home.html',{'items':items})
            else:
                return HttpResponse("PASSWORD INCORRECT")
        else:
            return HttpResponse("USER NOT FOUND")

def Item_detail(request,pk):
    item=Items.objects.get(id=pk)
    return render(request,'item_detail.html',{'item':item})
    
        

def SignUP(request):
    if request.method=="GET":
        return render(request,'register.html')
    elif request.method=="POST":
        u_name=request.POST.get("name")
        u_username=request.POST.get("username")
        u_password=request.POST.get("password")
        print(request.POST.get("name"))
        obj=UserApp(name=u_name,username=u_username,password=u_password)
        obj.save()
        return redirect('login')
    
def userproducts(request):
    products=products.objects.all()
    return render(request,'userproducts.html',{ 'product':products}) 
def product_list(requset):
    products=products.objects.all()
    return render(requset,'userproducts.html',{'products':products})


def change(request):
    if request.method=="POST":
        try:
            curr_pass=request.POST['cpassword']
            new_pass=request.POST['npassword']
            obj=UserApp.objects.filter(passwords=curr_pass).first()
            obj.passwords=new_pass
            obj.save()
            response=f"""<script>
            window.alert("password changed succesfully")
            window.location.href='/changesucces/';
            </script>"""
            return HttpResponse(response)
        except:
            response=f"""
                <script>
                window.alert("Current password is wrong")
                window.location.href='/change/';
                </script>
                """
            return HttpResponse(response)
        
def Home(request):
    return render(request,'home.html')

def changed_success(request):
    return render(request,'changesuccess.html')


def logout(request):
    request.session.clear()
    return redirect("/")


@require_POST
def add_to_cart(request, item_id):
    item = get_object_or_404(Items, id=item_id)
    CartItem.objects.create(item=item, name=item.name,price=item.price)  # Save the item's name
    return HttpResponse('Product added successfully!')

def view_cart(request):
    item=Items.objects.all()
    cart_items = CartItem.objects.all()  
    return render(request, 'view_cart.html', {'cart_items': cart_items})


def order_details(request):
    if request.method == 'POST':
        name = request.POST.get('name', '')
        address = request.POST.get('address', '')
        if name and address:
            order = Order.objects.create(
                name=name, 
                address=address,
                user=request.user if request.user.is_authenticated else None
            )
            messages.success(request, 'Order placed successfully!')
            return HttpResponse('order_success')  # Redirect to a success or confirmation page
        else:
            messages.error(request, 'Please fill in all fields.')

    return render(request, 'order_details.html')



def order_success_view(request):
    return render(request, 'order_success.html')

def view_orders(request):
    orders = Order.objects.all()  # Fetch all orders
    return render(request, 'view_orders.html', {'orders': orders})




def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    if request.method == 'POST':
        item_name = cart_item.name  # Capture the name before deletion for the confirmation message
        cart_item.delete()
        request.session['removed_item_name'] = item_name  # Store the removed item's name in the session
        return redirect('item_removed')  # Redirect to a new view that will show the confirmation

    return redirect('view_cart')

def item_removed(request):
    item_name = request.session.pop('removed_item_name', None)  # Retrieve and remove the item name from the session
    return render(request, 'item_removed.html', {'item_name': item_name})


def remove_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    order.delete()
    messages.add_message(request, messages.SUCCESS, 'Order removed successfully.')
    return redirect('order_removed')

def order_removed(request):
    return render(request, 'order_removed.html')