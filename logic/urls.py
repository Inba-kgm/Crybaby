from django.urls import path,include
from . views import*

urlpatterns = [
  path('',logic,name="logic"),
  path('decode/',decode,name="decode"),
]