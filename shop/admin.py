from django.contrib import admin

from shop.models import NewProduct

# Register your models here.
class NewProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'rating', 'discount', 'state', 'image')
    search_fields = ('name', 'category')

admin.site.register(NewProduct, NewProductAdmin)