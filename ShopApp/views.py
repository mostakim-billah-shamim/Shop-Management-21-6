from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import *


#-------------------Dashboard section--------------------

def DashboardPage(request):
    cont ={'data': ProductModel.objects.all()}
    return render(request, 'pages/dashboard.html', cont)




#-------------------Authen section--------------------

def RegPAge(request):
    if request.method == 'POST':
        user_type=request.POST.get('user_type')
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        con_password=request.POST.get('con_password')
        
        user_exist = UserModel.objects.filter(username=username)
        email_exist = UserModel.objects.filter(email=email)
        
        if user_exist or email_exist:
            return redirect('login')
        if password==con_password:
            UserModel.objects.create_user(
                user_type=user_type,
                username=username,
                email=email,
                password=password
            )
            return redirect('login')    
    return render(request, 'auth/registration.html')


def LoginPage(request):    
    if request.method == 'POST':
        username=request.POST.get('username')        
        password=request.POST.get('password')
        
        user= authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
    return render(request, 'auth/login.html')


def LogoutPage(request):
    logout(request)
    return redirect('dashboard')




#-------------------Category section--------------------


def CategoryPage(request):    
    if request.method == 'POST':
        name=request.POST.get('name') 
                
        cate_exist = CategoryModel.objects.filter(name__iexact=name)
        if cate_exist:
            return redirect('addProduct')
        else:
            CategoryModel.objects.create(
                name=name,
            )            
            return redirect('addCategory')
    return render(request, 'pages/addCategory.html')






#-------------------Product section--------------------

def ProductPage(request):
    data = CategoryModel.objects.all()
    if request.method == 'POST':
        name=request.POST.get('name')
        price=request.POST.get('price')
        description=request.POST.get('description')
        image=request.FILES.get('image')
        category=request.POST.get('category')
        
        ProductModel.objects.create(
            name=name,
            price=price,
            description=description,
            image=image,
            category_id=category
        )
        return redirect('dashboard')
    cont={'data':data}
    return render(request, 'pages/addProduct.html', cont)



def EditProductModel(request,id):
    data = ProductModel.objects.get(id=id)
    if request.method == 'POST':
        data.name=request.POST.get('name')
        data.price=request.POST.get('price')
        data.description=request.POST.get('description')
        
        
        
        if request.FILES.get('image'):
            data.image=request.FILES.get('image')
        if request.POST.get('category'):
            data.category_id=request.POST.get('category')
        data.save()
        return redirect('dashboard')
    cdata= CategoryModel.objects.all()
    cont={'data':data, 'cdata':cdata}
    return render(request, 'pages/editProduct.html', cont)

def DeleteProduct(request,id):
    ProductModel.objects.get(id=id).delete()
    return redirect('dashboard')


#-------------------Order section--------------------        


def ViewProduct(request,id):
    data = ProductModel.objects.get(id=id)
    if request.method == 'POST':
        quantity=int(request.POST.get('quantity'))
        
        total=data.price*quantity        
        
        OrderModel.objects.create(
            user=request.user,
            product=data,
            quantity=quantity,
            status='pending',
            total=total            
        )
        return redirect('orderlist')
    cont={'data':data}
    return render(request, 'pages/ViewProduct.html', cont)


def OrderList(request):
    if request.user.user_type == 'admin':
        data = OrderModel.objects.all()
    else:
        data = OrderModel.objects.filter(user=request.user)
    cont = {'data': data}
    return render(request, 'pages/orderlist.html', cont)

def OrderDelete(reqeust,id):
    OrderModel.objects.get(id=id).delete()
    return redirect('orderlist')




# Create your views here.
