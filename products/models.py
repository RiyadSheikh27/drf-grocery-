from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    category_name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, blank=True)

    def save(self, *args, **kwargs):
        self.slug = slugify(self.category_name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.category_name

class QuantityVariant(models.Model):
    qname = models.CharField(max_length=100)

    def __str__(self):
        return self.qname

class ColorVariant(models.Model):
    cname = models.CharField(max_length=100)
    code = models.CharField(max_length=100)

    def __str__(self):
        return self.cname

class SizeVariant(models.Model):
    sname = models.CharField(max_length=100)

    def __str__(self):
        return self.sname

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='static/products')
    price = models.CharField(max_length=20)
    description = models.TextField()
    stock = models.IntegerField(default=100)

    quantity_type = models.ForeignKey(QuantityVariant, on_delete=models.PROTECT)
    color_type = models.ForeignKey(
        ColorVariant,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )
    size_type = models.ManyToManyField(
        SizeVariant,
        blank=True
    )

    def __str__(self):
        return self.product_name

class ProductImages(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='static/products')

    def __str__(self):
        return f"Image for {self.product.product_name}"