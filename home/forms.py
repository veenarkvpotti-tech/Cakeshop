from django import forms
from .models import *

class Prdct_form(forms.ModelForm):
     class Meta:
           model= Prdct_tbl
           fields=['name','price','desp','image']