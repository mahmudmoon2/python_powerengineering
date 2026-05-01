from django.shortcuts import render, get_object_or_404, redirect
from django.core.mail import send_mail
from django.contrib import messages
from django.conf import settings
from .models import Product, Carousel

def home(request):
    # ডাটাবেস থেকে শুধুমাত্র লেটেস্ট ৮টি অ্যাক্টিভ প্রোডাক্ট ফেচ করা হচ্ছে
    latest_products = Product.objects.filter(is_active=True)[:8]

    # ক্যারোজেল ইমেজ ফেচ করা
    carousel_images = Carousel.objects.filter(is_active=True).order_by('order')

    # কন্টাক্ট ফর্ম সাবমিট হলে ইমেইল পাঠানোর লজিক
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        
        subject = f"New Contact Request from {name}"
        email_message = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"
        
        try:
            send_mail(
                subject,
                email_message,
                settings.DEFAULT_FROM_EMAIL, # এটি settings.py এ আমরা পরে সেট করব
                ['sales@powerengineeringbd.com'], # তোমার ক্লায়েন্টের ইমেইল
                fail_silently=False,
            )
            messages.success(request, "Thank you! Your message has been sent successfully.")
        except Exception as e:
            messages.error(request, "Sorry, something went wrong. Please try again or use WhatsApp.")
            
        return redirect('home') # ফর্ম সাবমিট শেষে আবার হোম পেইজেই লোড হবে

    context = {
        'products': latest_products,
        'carousel_images': carousel_images,
    }
    return render(request, 'products/home.html', context)

def product_list(request):
    # 'View All' পেইজের জন্য সব অ্যাক্টিভ প্রোডাক্ট ফেচ করা
    all_products = Product.objects.filter(is_active=True)
    return render(request, 'products/product_list.html', {'products': all_products})

def product_detail(request, product_id):
    # সিঙ্গেল প্রোডাক্ট ডিটেইলস ফেচ করা
    product = get_object_or_404(Product, id=product_id, is_active=True)
    return render(request, 'products/product_detail.html', {'product': product})