from django.contrib import admin
from . models import StockDetail,Product,StockTransaction

# Register your models here.
admin.site.register(StockDetail)
admin.site.register(Product)
admin.site.register(StockTransaction)