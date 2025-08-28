from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    
    # Page URLs
    path('about-us/', views.about_us, name='about_us'),
    path('we-offer/', views.we_offer, name='we_offer'),
    path('speakers/', views.speakers, name='speakers'),
    path('speakers-single/', views.speakers_single, name='speakers_single'),
    path('faqs/', views.faqs, name='faqs'),
    path('pricing/', views.pricing, name='pricing'),
    path('gallery/', views.gallery, name='gallery'),
    path('testimonial/', views.testimonial, name='testimonial'),
    path('privacy-policy/', views.privacy_policy, name='privacy_policy'),
    path('terms-conditions/', views.terms_conditions, name='terms_conditions'),
    path('sign-in/', views.sign_in, name='sign_in'),
    path('sign-up/', views.sign_up, name='sign_up'),
    
    # Blog URLs
    path('blog/', views.blog, name='blog'),
    path('blog-list/', views.blog_list, name='blog_list'),
    path('blog-grid/', views.blog_grid, name='blog_grid'),
    path('blog-single/', views.blog_single, name='blog_single'),
    path('blog-single-sidebar/', views.blog_single_sidebar, name='blog_single_sidebar'),
    
    # Shop URLs
    path('shop/', views.shop, name='shop'),
    path('shop-single/', views.shop_single, name='shop_single'),
    path('checkout/', views.checkout, name='checkout'),
    path('cart/', views.cart, name='cart'),
    
    # Event URLs
    path('event-single/', views.event_single, name='event_single'),
    path('schedule/', views.schedule, name='schedule'),
    
    # Contact URL
    path('contact/', views.contact, name='contact'),

    path('event-list/', views.event_list, name='event_list'),
    path('sponsor/', views.sponsor, name='sponsor'),
    path('ticket/', views.ticket, name='ticket'),
    path('ticket-single/', views.ticket_single, name='ticket_single'),
    path('wishlist/', views.wishlist, name='wishlist'),

]
