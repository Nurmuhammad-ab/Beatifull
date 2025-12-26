from django.urls import path
from blog.views import index, about, contact, client, product, detail

urlpatterns = [
    path('', index, name='index'),
    path('about', about, name='about'),
    path('contact', contact, name='contact'),
    path('client', client, name='client'),
    path('product', product, name='product'),
    path('detail/<int:id>/', detail, name='detail')
]
