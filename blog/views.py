from django.shortcuts import render
from .models import Beauty, Product, About, Customers, Get
# Create your views here.
def index(request):
    title='home'
    beauty=Beauty.objects.all()
    product=Product.objects.all()
    about=About.objects.all().first()
    customers=Customers.objects.all()
    get=Get.objects.all().first()
    malumotlar={
        'title':title,
        'beauty':beauty,
        'product':product,
        'about':about,
        'customers':customers,
        'get':get
    }
    return render(request,'index.html',context=malumotlar)
def about(request):
    title='about'
    about = About.objects.all().first()
    malumotlar={
        'title':title,
        'about':about,
    }
    return render(request,'about.html',context=malumotlar)
def contact(request):
    title='contact'
    get = Get.objects.all().first()
    malumotlar={
        'title':title,
        'get':get,
    }
    return render(request,'contact.html',context=malumotlar)
def client(request):
    title='client'
    malumotlar={
        'title':title
    }
    return render(request,'client.html',context=malumotlar)
def product(request):
    title='product'
    product= Product.objects.all()
    malumotlar={
        'title':title,
        'product': product,
    }
    return render(request,'product.html',context=malumotlar)



def detail(request,id):
    title = 'detail'
    product = Product.objects.get(id=id)
    malumotlar={
        'title':title,
        'product':product
    }
    return render(request, 'detail.html', context=malumotlar)
def beauty(request):
    title='beauty'
    beauty=Beauty.objects.all()
    malumotlar={
        'title':title,
        'beauty':beauty,
}
    return render(request,'beauty', context=malumotlar)

def detail(request,id):
    title = 'detail'
    beauty = Beauty.objects.get(id=id)
    malumotlar={
        'title':title,
        'beauty':beauty
    }
    return render (request,'detail.html', context=malumotlar)