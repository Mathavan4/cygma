# myapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    # add other named urls for about, products, enquiry...
    path('about/', views.about_us, name='about_us'),  # placeholder    
    path('products/', views.product_categories, name='product_categories'),
    path('products/filter/', views.filter_page, name='filter_page'),  # "All Products"
    path('products/filter/<int:main_image_id>/', views.filter_page, name='filter_selected'),  # specific category

    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('enquiry/', views.enquiry_view, name='enquiry'),
    path('enquiry/success/', views.enquiry_success, name='enquiry_success'),
]
