from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # What columns to show in the product list
    list_display = ('title', 'is_active', 'created_at')
    
    # Allows the client to quickly filter by availability or date
    list_filter = ('is_active', 'created_at')
    
    # Adds a search bar for easy finding
    search_fields = ('title', 'short_description')
    
    # Client can check/uncheck availability directly from the list view without opening the product
    list_editable = ('is_active',) 
    
    # Read-only fields that the client shouldn't edit
    readonly_fields = ('created_at', 'updated_at')
    
    # Organizes the input form into clean sections
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'image', 'is_active')
        }),
        ('Detailed Information', {
            'fields': ('short_description', 'detailed_description')
        }),
    )
    
    
from .models import Carousel

@admin.register(Carousel)
class CarouselAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'order')
    list_editable = ('is_active', 'order') # এডমিন প্যানেলের লিস্ট থেকেই এক্টিভ/ডিএক্টিভ ও সিরিয়াল চেঞ্জ করা যাবে
    search_fields = ('title',)