from django.contrib import admin
from .models import Category, QuantityVariant, ColorVariant, SizeVariant, Product, ProductImages

class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'category', 'price', 'stock')
    filter_horizontal = ('size_type',)
    fieldsets = (
        (None, {
            'fields': ('product_name', 'category', 'image', 'price', 'description', 'stock')
        }),
        ('Variants', {
            'fields': ('quantity_type', 'color_type', 'size_type'),
            'classes': ('collapse',)
        }),
    )

admin.site.register(Category)
admin.site.register(QuantityVariant)
admin.site.register(ColorVariant)
admin.site.register(SizeVariant)
admin.site.register(Product, ProductAdmin)
admin.site.register(ProductImages)