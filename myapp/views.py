# myapp/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from django.core.mail import send_mail
from .forms import EnquiryForm
from django.conf import settings

def home(request):
    site_settings = SiteSettings.objects.first()
    banners = Banner.objects.filter(active=True).order_by('order', '-created')
    section_image = Section1.objects.filter(active=True).first()
    section2 = Section2.objects.filter(active=True).first()
    sections = ImageSection.objects.all()
    center_section = CenterImageSection.objects.filter(active=True).first()
    faq_section = FAQSection.objects.filter(active=True).first()
    faq_items = faq_section.questions.all().order_by('order') if faq_section else None

    context = {
        'site_settings': site_settings,
        'banners': banners,
        'section_image': section_image,
        'section2': section2,
        'sections': sections,
        'center_section': center_section,
        'faq_section': faq_section,
        'faq_items': faq_items,
    }
    return render(request, 'myapp/home.html', context)



def product_categories(request):
    section = MainSection.objects.first()
    main_images = section.images.all() if section else []

    context = {
        'section': section,
        'main_images': main_images,
        'main_image': None,
    }
    return render(request, 'myapp/product_categories.html', context)


def filter_page(request, main_image_id=None):
    # Left side: categories from first HTML image titles
    section = MainSection.objects.first()
    all_main_images = section.images.all() if section else []

    # Right side: images of selected category
    if main_image_id:
        main_image = get_object_or_404(MainImage, id=main_image_id)
        filtered_images = FilterText.objects.filter(mainImage=main_image)
    else:
        main_image = None
        # All products: all images from all categories
        filtered_images = FilterText.objects.all()

    context = {
        'main_images': all_main_images,       # categories for left menu
        'main_image': main_image,             # selected category
        'filtered_images': filtered_images,   # images to show on right
    }
    return render(request, 'myapp/filter_page.html', context)


# Product detail page
def product_detail(request, product_id):
    product = get_object_or_404(FilterText, id=product_id)
    return render(request, 'myapp/product_detail.html', {'product': product})

# from django.shortcuts import render
# from .models import Category, FilterText, FilterImage

# def gallery(request):
#     categories = Category.objects.filter(active=True)  # only active categories
#     filters = FilterText.objects.filter(active=True)   # only active filters
#     images = FilterImage.objects.all()                 # all images for now

#     context = {
#         'categories': categories,
#         'filters': filters,
#         'images': images,
#     }
#     return render(request, 'myapp/product_details.html', context)



# def image_detail(request, image_id):
#     image = get_object_or_404(FilterImage, id=image_id)
#     return render(request, 'myapp/image_detail.html', {'image': image})




def about_us(request):
    about = AboutUs.objects.first()
    images = AboutUsImage.objects.all()
    section = AboutUsSection.objects.first()
    about_us1 = AboutUs1.objects.prefetch_related('descriptions').first()
    feature_section = AboutUsFeatureSection.objects.first()
    context = {
        'about': about,
        'images': images,
        'section': section,
        'about_us1': about_us1,
        'feature_section': feature_section,
    }
    return render(request, 'myapp/about_us.html', context)




def enquiry_view(request):
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save(commit=False)
            # convert list of products to comma string
            enquiry.products = ', '.join(form.cleaned_data['products'])
            enquiry.save()

            # === Send email to admin ===
            subject = f"New Enquiry from {enquiry.name}"
            message = f"""
Name: {enquiry.name}
Mobile: {enquiry.mobile_number}
Email: {enquiry.email}
Subject: {enquiry.subject}
Products: {enquiry.products}
Message: {enquiry.message}
"""
            admin_email = settings.DEFAULT_FROM_EMAIL  # or your admin email
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [admin_email])

            # === Send confirmation email to user ===
            user_subject = "Thank you for your enquiry!"
            user_message = f"""
Dear {enquiry.name},

Thank you for contacting us. We have received your enquiry successfully.
Our team will get back to you soon.

Here’s a copy of your enquiry details:
-----------------------------------
Subject: {enquiry.subject}
Products: {enquiry.products}
Message: {enquiry.message}

Regards,
Your Company Name
"""
            send_mail(user_subject, user_message, settings.DEFAULT_FROM_EMAIL, [enquiry.email])

            return redirect('enquiry_success')  # success page
    else:
        form = EnquiryForm()

    return render(request, 'myapp/enquiry.html', {'form': form})

def enquiry_success(request):
    # you can pass extra data if you want
    return render(request, 'myapp/greeding.html')