from django.db import models

class SiteSettings(models.Model):
    logo = models.ImageField(upload_to='logos/', help_text="Website logo (used in navbar & footer)")
    website_url = models.URLField(default="http://www.example.com")
    email = models.EmailField(default="info@example.com")

    phone1 = models.CharField(max_length=20, blank=True, null=True)
    phone2 = models.CharField(max_length=20, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)

    # Quick Links (optional, but editable from admin)
    quick_link1 = models.CharField(max_length=100, default="Categories")
    quick_link1_url = models.CharField(max_length=255, default="#")
    quick_link2 = models.CharField(max_length=100, default="About Us")
    quick_link2_url = models.CharField(max_length=255, default="#")
    quick_link3 = models.CharField(max_length=100, default="Enquiry")
    quick_link3_url = models.CharField(max_length=255, default="#")

    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return "Site Settings"


class Banner(models.Model):
    title = models.CharField(max_length=200, blank=True)
    subtitle = models.CharField(max_length=300, blank=True)
    image = models.ImageField(upload_to='banners/')
    order = models.PositiveIntegerField(default=0, help_text="Lower numbers show first")
    active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created']

    def __str__(self):
        return self.title or f"Banner {self.pk}"
    
class Section1(models.Model):
    image = models.ImageField(upload_to='section1/')
    active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Section1 img"

    def __str__(self):
        return f"Section1 Image ({'Active' if self.active else 'Inactive'})"

class Section2(models.Model):
    heading = models.CharField(max_length=200, default="Section 2 Heading")
    active = models.BooleanField(default=True)  # optional, to enable/disable section

    def __str__(self):
        return self.heading


class Section2Image(models.Model):
    section = models.ForeignKey(Section2, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='section2/')
    text = models.CharField(max_length=200, blank=True)  # text inside image
    order = models.PositiveIntegerField(default=0)  # optional, for ordering images

    def __str__(self):
        return f"Image {self.id} of {self.section.heading}"
    


class ImageSection(models.Model):
    heading = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    button_text = models.CharField(max_length=50, default='View')
    button_link = models.URLField(blank=True)

    def __str__(self):
        return self.heading

class SectionImage(models.Model):
    section = models.ForeignKey(ImageSection, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='section_images/')
    image_text = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.image_text or f"Image {self.id}"


class CenterImageSection(models.Model):
    image = models.ImageField(upload_to='center_image_section/')
    heading = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.heading or f"Center Image Section {self.id}"



class FAQSection(models.Model):
    heading = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.heading or f"FAQ Section {self.id}"

class FAQItem(models.Model):
    section = models.ForeignKey(FAQSection, on_delete=models.CASCADE, related_name='questions')
    question = models.CharField(max_length=300)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0)  # optional, for ordering questions

    def __str__(self):
        return self.question


class AboutUs(models.Model):
    heading = models.CharField(max_length=200, help_text="Enter the heading for About Us")
    description = models.TextField(help_text="Enter description content here")

    def __str__(self):
        return self.heading
    

class AboutUsImage(models.Model):
    image = models.ImageField(
        upload_to='about_us_images/',
        help_text="Upload image (jpg/png)"
    )
    alt_text = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Alt text for image (optional)"
    )

    def __str__(self):
        return f"About Us Image {self.id}"


class AboutUsSection(models.Model):
    heading = models.CharField(max_length=200, help_text="Section heading (e.g., Our Beginnings)")
    description = models.TextField(help_text="Section description text")

    def __str__(self):
        return self.heading
    


class AboutUs1(models.Model):
    heading = models.CharField(max_length=200)  # Main heading
    def __str__(self):
        return self.heading

class AboutUsDescription(models.Model):
    about = models.ForeignKey(AboutUs1, on_delete=models.CASCADE, related_name='descriptions')
    title = models.CharField(max_length=200, blank=True)  # Extra heading for each box
    description = models.TextField()
    def __str__(self):
        return self.title or self.description[:50]



class AboutUsFeatureSection(models.Model):
    heading = models.CharField(
        max_length=200,
        help_text="Main heading for the text part"
    )
    image = models.ImageField(
        upload_to='about_us_features/',
        help_text="Upload the right-side image"
    )

    def __str__(self):
        return self.heading


class AboutUsFeaturePoint(models.Model):
    section = models.ForeignKey(
        AboutUsFeatureSection,
        on_delete=models.CASCADE,
        related_name='points'
    )
    text = models.CharField(max_length=255, help_text="Bullet point text")

    def __str__(self):
        return f"{self.section.heading} - {self.text[:40]}"


class Enquiry(models.Model):
    name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    # Products - store selected products as comma-separated
    products = models.TextField(blank=True)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"




class MainSection(models.Model):
    heading = models.CharField(max_length=200)
    def __str__(self):
        return self.heading


class MainImage(models.Model):
    section = models.ForeignKey(MainSection, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='main_section/')
    title = models.CharField(max_length=200)  # text under image

    def __str__(self):
        return self.title
    


# # Category / Heading
class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name


# # Filter Text under category
class FilterText(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='filters')
    mainImage = models.ForeignKey(MainImage, on_delete=models.CASCADE, related_name='filter')
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='filter_images/')
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    reference_id = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)
    row1_heading = models.CharField(max_length=200, blank=True)
    row1_description = models.TextField(blank=True)
    row2_heading = models.CharField(max_length=200, blank=True)
    row2_list = models.TextField(default=list, blank=True)
    row3_heading = models.CharField(max_length=200, blank=True)
    row3_list = models.TextField(default=list, blank=True)

    class Meta:
        verbose_name = "product details add section"
        verbose_name_plural = "product details add section"


    def __str__(self):
        return f"{self.name} ({self.category.name})"
#     def __str__(self):
#         return f"{self.name} ({self.category.name})"


# # ✅ Final FilterImage model (keep only this one)
# class FilterImage(models.Model):
#     filter_text = models.ForeignKey(FilterText, on_delete=models.CASCADE, related_name='images')
#     image = models.ImageField(upload_to='filter_images/')
#     caption = models.CharField(max_length=200, blank=True)
    
#     link1 = models.CharField(max_length=100, blank=True)
#     link2 = models.CharField(max_length=100, blank=True)
#     product_name = models.CharField(max_length=200, blank=True)
#     heading = models.CharField(max_length=200, blank=True)
#     price = models.CharField(max_length=50, blank=True)
#     reference_id = models.CharField(max_length=50, blank=True)
#     description_list = models.JSONField(default=list, blank=True)

#     row1_heading = models.CharField(max_length=200, blank=True)
#     row1_description = models.TextField(blank=True)
#     row2_heading = models.CharField(max_length=200, blank=True)
#     row2_list = models.JSONField(default=list, blank=True)
#     row3_heading = models.CharField(max_length=200, blank=True)
#     row3_list = models.JSONField(default=list, blank=True)

#     uploaded_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         ordering = ['uploaded_at']

#     def __str__(self):
#         return f"Image for {self.filter_text.name}"
