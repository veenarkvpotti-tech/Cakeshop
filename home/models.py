from django.db import models

# Create your models here.
class Reg_tbl(models.Model):
   name= models.CharField(max_length=50,null=True,blank=True)
   number=models.CharField(max_length=12,null=True,blank=True)
   mail=models.EmailField(unique=True,null=True,blank=True)
   password=models.CharField(max_length=13,null=True,blank=True)

class Prdct_tbl(models.Model):
   name=models.CharField(max_length=200)
   price=models.DecimalField(max_digits=10,decimal_places=2)
   desp=models.TextField()
   image=models.ImageField(upload_to='products/')
   added_on=models.DateTimeField(auto_now_add=True)

class Cart(models.Model):
   product=models.ForeignKey(Prdct_tbl,on_delete=models.CASCADE)
   user_mail=models.CharField(max_length=40)
   quty=models.PositiveIntegerField(default=1)

   
   

  