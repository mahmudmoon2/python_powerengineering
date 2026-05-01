from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=200, verbose_name="Product Name")
    image = models.ImageField(upload_to='products/', verbose_name="Product Image")
    short_description = models.CharField(
        max_length=250, 
        help_text="Short description for the home page and product list. (Max 250 characters)"
    )
    detailed_description = models.TextField(
        help_text="Full specifications and details for the product details page."
    )
    is_active = models.BooleanField(default=True, verbose_name="Available in Stock")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at'] # This ensures the newest products are shown first
        verbose_name = "Product"
        verbose_name_plural = "Products"

    def __str__(self):
        return self.title
    
    
class Carousel(models.Model):
    title = models.CharField(max_length=200, blank=True, null=True, help_text="Main heading for the slider (optional)")
    subtitle = models.CharField(max_length=250, blank=True, null=True, help_text="Small text below heading (optional)")
    image = models.ImageField(upload_to='carousel/', verbose_name="Slider Image")
    is_active = models.BooleanField(default=True, verbose_name="Show on Website")
    order = models.IntegerField(default=0, help_text="Lower numbers show first (e.g. 1, 2, 3)")

    class Meta:
        ordering = ['order', '-id']
        verbose_name = "Carousel Image"
        verbose_name_plural = "Carousel Images"

    def __str__(self):
        return self.title if self.title else f"Slider Image {self.id}"