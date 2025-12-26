from django.contrib import admin
from .models import Beauty, Product, About, Customers, Get
# Register your models here.
admin.site.register(Beauty)
admin.site.register(About)
admin.site.register(Customers)
admin.site.register(Get)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'text')
    search_fields = ('name',)
    list_filter = ('name',)
    prepopulated_fields = {"bosh": ('name', 'text')}
    ordering = ('name',)

