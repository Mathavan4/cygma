from django.contrib import admin
from .models import *


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ('website_url', 'email', 'phone1', 'phone2')


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'order', 'active')
    list_editable = ('order', 'active')
    fields = ('title', 'subtitle', 'image', 'order', 'active')

@admin.register(Section1)
class Section1Admin(admin.ModelAdmin):
    list_display = ('id', 'active')

class Section2ImageInline(admin.TabularInline):
    model = Section2Image
    extra = 1

class Section2Admin(admin.ModelAdmin):
    inlines = [Section2ImageInline]

admin.site.register(Section2, Section2Admin)


class SectionImageInline(admin.TabularInline):
    model = SectionImage
    extra = 1

@admin.register(ImageSection)
class ImageSectionAdmin(admin.ModelAdmin):
    inlines = [SectionImageInline]
    list_display = ('heading', 'button_text')


@admin.register(CenterImageSection)
class CenterImageSectionAdmin(admin.ModelAdmin):
    list_display = ('heading', 'active')




class FAQItemInline(admin.TabularInline):
    model = FAQItem
    extra = 1  # number of empty items to show

@admin.register(FAQSection)
class FAQSectionAdmin(admin.ModelAdmin):
    inlines = [FAQItemInline]
    list_display = ('heading', 'active')


@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ('heading',)


@admin.register(AboutUsImage)
class AboutUsImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'alt_text')
    list_per_page = 20

admin.site.register(AboutUsSection)

class AboutUsDescriptionInline(admin.TabularInline):
    model = AboutUsDescription
    extra = 1  # One empty box by default

class AboutUs1Admin(admin.ModelAdmin):
    inlines = [AboutUsDescriptionInline]

admin.site.register(AboutUs1, AboutUs1Admin)

class AboutUsFeaturePointInline(admin.TabularInline):
    model = AboutUsFeaturePoint
    extra = 1

@admin.register(AboutUsFeatureSection)
class AboutUsFeatureSectionAdmin(admin.ModelAdmin):
    inlines = [AboutUsFeaturePointInline]
    list_display = ['heading']


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'mobile_number', 'subject', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'subject')







# Inline for Main Images under Main Section
class MainImageInline(admin.TabularInline):
    model = MainImage
    extra = 1

# Admin for Main Section
@admin.register(MainSection)
class MainSectionAdmin(admin.ModelAdmin):
    list_display = ('heading',)
    inlines = [MainImageInline]


# Admin for Main Image
@admin.register(MainImage)
class MainImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'section')
    list_filter = ('section',)
    search_fields = ('title',)


# Admin for Category
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


# Admin for FilterText
@admin.register(FilterText)
class FilterTextAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'mainImage', 'price', 'reference_id')
    list_filter = ('category', 'mainImage')
    search_fields = ('name', 'reference_id', 'description')
    readonly_fields = ()
