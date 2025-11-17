from django.contrib import admin

from shop.models import Category,Product

class CategoryAdmin(admin.ModelAdmin):

    list_display = ['name','slug','discount_percentage']
    list_editable = ['discount_percentage']
    prepopulated_fields={'slug':('name',)}

admin.site.register(Category, CategoryAdmin)

class ProductAdmin(admin.ModelAdmin):
    list_display=['name','price','stock','available','created','updated','discount_percentage']
    list_editable=['price','stock','available','discount_percentage']
    prepopulated_fields={'slug':('name',)}
    list_per_page=20


admin.site.register(Product,ProductAdmin)