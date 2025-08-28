from django.shortcuts import render


def home(request):
    """
    Home page view for Think Events.
    Renders the index.html template with company information.
    """
    context = {
        'company_name': 'Think Events',
        'tagline': "Uganda's Premier Event Management Firm",
        'phone': '+256 787 117 865',
        'email': 'info@thinkevents.ug',
        'location': 'Kampala, Uganda',
    }
    return render(request, 'index.html', context)


# Page views
def about_us(request):
    return render(request, 'about-us.html')

def we_offer(request):
    return render(request, 'we-offer.html')

def speakers(request):
    return render(request, 'speakers.html')

def speakers_single(request):
    return render(request, 'speakers-single.html')

def faqs(request):
    return render(request, 'faqs.html')

def pricing(request):
    return render(request, 'pricing.html')

def gallery(request):
    return render(request, 'gallery.html')

def testimonial(request):
    return render(request, 'testimonial.html')

def privacy_policy(request):
    return render(request, 'privacy-policy.html')

def terms_conditions(request):
    return render(request, 'terms-conditions.html')

def sign_in(request):
    return render(request, 'sign-in.html')

def sign_up(request):
    return render(request, 'sign-up.html')

# Blog views
def blog(request):
    return render(request, 'blog.html')

def blog_list(request):
    return render(request, 'blog-2.html')

def blog_grid(request):
    return render(request, 'blog-3.html')

def blog_single(request):
    return render(request, 'blog-single.html')

def blog_single_sidebar(request):
    return render(request, 'blog-single-2.html')

# Shop views
def shop(request):
    return render(request, 'shop.html')

def shop_single(request):
    return render(request, 'shop-single.html')

def checkout(request):
    return render(request, 'checkout.html')

def cart(request):
    return render(request, 'cart.html')

# Event views
def event_single(request):
    return render(request, 'event-single.html')

def schedule(request):
    return render(request, 'schedule.html')

# Contact view
def contact(request):
    return render(request, 'contact.html')


# Additional views for complete navigation
def event_list(request):
    return render(request, 'event-single.html')  # Redirect to event single for now

def sponsor(request):
    return render(request, 'contact.html')  # Redirect to contact for sponsor inquiries

def ticket(request):
    return render(request, 'contact.html')  # Redirect to contact for ticket inquiries

def ticket_single(request):
    return render(request, 'contact.html')  # Redirect to contact for ticket details

def wishlist(request):
    return render(request, 'shop.html')  # Redirect to shop for wishlist
