from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.core.mail import send_mail
from django.conf import settings

from .models import *
from .forms import *

# Create your views here.

def index(request):
    return render(request,'index.html')

def reg_view(request):
    return render(request,'register.html')

def cake_view(request):
    return render(request,'cakes.html')

def home_view(request):
    return render(request,'home.html')

def about_view(request):
    return render(request,'about.html')

def login_view(request):
    return render(request,'login.html')

def admin_home(request):
    return render(request,'admin_home.html')

def user_home(request):
    return render(request,'user_home.html')

def reg_view(request):
    if request.method=='POST':
       full_name=request.POST.get('name')
       number=request.POST.get('phone')
       mail=request.POST.get('email')  
       pwd=request.POST.get('password')  
       #save th db
       obj=Reg_tbl.objects.create(
        name=full_name,
        # table_rows=html
        number=number,
        mail=mail,
        password=pwd

       )

       
       obj.save()
       return render(request,'login.html')

    return render(request,'register.html')

ADMIN_EMAIL='admin@gmail.com'
ADMIN_PWD='admin123'



def login_view(request):
        if request.method=='POST':
            email=request.POST.get('email')
            pwd=request.POST.get('password')


            #admin login module

            if email==ADMIN_EMAIL and pwd==ADMIN_PWD:
                request.session['role']='admin'
                request.session['mail']=email
                return redirect('admin_home')
             #user login
            obj=Reg_tbl.objects.filter(mail=email,password=pwd)
            if obj.exists():
                user=obj.first()
                request.session['role']='user'
                request.session['mail']=user.mail
                request.session['user_id']=user.id
                return redirect('view_prct')
            else:
                msg='invalid mail and password'
                return render(request,'login.html',{'msg':msg})
        return render(request,'login.html')

def logout_view(request):
    request.session.flush()
    return redirect('login_view')

def proct_list_admin(request):
    prdcts=Prdct_tbl.objects.all()
    return render(request,'prdct_list_admin.html',{'prdcts':prdcts})

def upload_prdct(request):
    if request.method=='POST':
        form=Prdct_form(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('proct_list_admin')
    else:
        forms=Prdct_form()
    return render(request,'upload.html',{'forms':forms})

def delete_product(request,product_id):
    prdct=Prdct_tbl.objects.filter(id=product_id)
    if prdct.exists():
        prdct.delete()
    return redirect('proct_list_admin')

def update_product(request,product_id):
    prdct=Prdct_tbl.objects.filter(id=product_id).first()
    if not prdct:
        return redirect('proct_list_admin')
    if request.method=='POST':
        form=Prdct_form(request.POST,request.FILES,instance=prdct)
        if form.is_valid():
            form.save()
            return redirect('proct_list_admin')
    else:
        forms=Prdct_form(instance=prdct)
    return render(request,'update_prdct.html',{'forms':forms})

def view_prct(request):
    prdct=Prdct_tbl.objects.all()
    return render(request,'view_prct_user.html',{'prdct':prdct})

def add_to_cart(request,product_id):
    if request.method=='POST':
        prdct=Prdct_tbl.objects.get(id=product_id)
        user_mail=request.session['mail']

        cart_item,created=Cart.objects.get_or_create(product=prdct,user_mail=user_mail)
        if not created:
            cart_item.quty+=1
            cart_item.save()

        send_add_to_cart_email(user_mail,prdct.name)
        return redirect('view_cart')
    
def view_cart(request):
    user_mail=request.session['mail']
    cart_items=Cart.objects.filter(user_mail=user_mail)

    for item in cart_items:
        item.subtotal=item.product.price * item.quty

    total=sum(item.subtotal for item in cart_items)
    return render(request,'view_cart.html',{'cart_items':cart_items,'total':total})

def update_quantity(request,cart_id,action):
    cart_item=get_object_or_404(Cart,id=cart_id)
    if action=='increase':
        cart_item.quty+=1
    elif action=='decrease' and cart_item.quty > 1:
         cart_item.quty-=1
    cart_item.save()
    return redirect('view_cart')

def remove_cart_item(request,cart_id):
    cart_item=get_object_or_404(Cart,id=cart_id)
    cart_item.delete()
    return redirect(view_cart)

def send_add_to_cart_email(user_email,product_name):
    subject='Product Added to cart'
    message=f'Successfully "{product_name}" to your cart'
    from_email=settings.EMAIL_HOST_USER
    recipient_list=[user_email]
    send_mail(subject,message,from_email,recipient_list,fail_silently=False)






    


    


             




    
    


   