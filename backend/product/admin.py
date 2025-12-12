from django.contrib import admin
from django.utils.html import format_html
from .models import *

# Register your models here.

# Inline classes for nested models
class ShortDetailInline(admin.TabularInline):
    model = ShortDetail
    extra = 1
    fields = ['short_text']


class ProductMinUnitInline(admin.TabularInline):
    model = ProductMinUnit
    extra = 1
    fields = ['unit_name', 'unit_price']


class ProductMaxUnitInline(admin.TabularInline):
    model = ProductMaxUnit
    extra = 1
    fields = ['unit_name']


class ProductDiscountInline(admin.TabularInline):
    model = ProductDiscount
    extra = 1
    fields = ['number_of_units', 'discount_percentage']


class ProductColorInline(admin.TabularInline):
    model = ProductColor
    extra = 1
    fields = ['color']


class ProductSizeInline(admin.TabularInline):
    model = ProductSize
    extra = 1
    fields = ['size']


class ProductHeadingInline(admin.TabularInline):
    model = ProductHeading
    extra = 1
    fields = ['heading']


class ProductPointInline(admin.TabularInline):
    model = ProductPoint
    extra = 1
    fields = ['point']


class ProductFacilityInline(admin.TabularInline):
    model = ProductFacility
    extra = 1
    fields = ['facility_key', 'facility']


class DeliveryFacilityInline(admin.TabularInline):
    model = DeliveryFacility
    extra = 1
    fields = ['delivery_facility']


class ProductShapeInline(admin.TabularInline):
    model = ProductShape
    extra = 1
    fields = ['shape_key', 'shape']


class ProductTechnologyInline(admin.TabularInline):
    model = ProductTechnology
    extra = 1
    fields = ['technology_key', 'technology']


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ['image', 'image_preview']
    readonly_fields = ['image_preview']
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" height="100" />', obj.image.url)
        return "No Image"
    image_preview.short_description = 'Preview'


class ProductFaqInline(admin.TabularInline):
    model = ProductFaq
    extra = 1
    fields = ['question', 'answer']


class ProductRatingInline(admin.TabularInline):
    model = ProductRating
    extra = 1
    fields = ['comment', 'rating', 'created_at']
    readonly_fields = ['created_at']


class DeliveryMethodInline(admin.TabularInline):
    model = DeliveryMethod
    extra = 1
    fields = ['delivery_type']


# Inlines for main description
class ProductMainDescriptionSubHeadingInline(admin.TabularInline):
    model = ProductMainDescriptionSubHeading
    extra = 1
    fields = ['sub_heading']


class SubHeadingPointInline(admin.TabularInline):
    model = SubHeadingPoint
    extra = 1
    fields = ['point_text']


class MainHeadingPointInline(admin.TabularInline):
    model = MainHeadingPoint
    extra = 1
    fields = ['heading_point']


class ProductMainDescriptionImageInline(admin.TabularInline):
    model = ProductMainDescriptionImage
    extra = 1
    fields = ['image', 'image_preview']
    readonly_fields = ['image_preview']
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" height="100" />', obj.image.url)
        return "No Image"
    image_preview.short_description = 'Preview'


class ProductMainDescriptionHeadingInline(admin.TabularInline):
    model = ProductMainDescriptionHeading
    extra = 1
    fields = ['heading']
    inlines = [ProductMainDescriptionSubHeadingInline, MainHeadingPointInline, ProductMainDescriptionImageInline]


# Custom Admin Classes
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent', 'product_count', 'subcategory_count']
    list_filter = ['parent']
    search_fields = ['name']
    prepopulated_fields = {'name': ('name',)}
    
    def product_count(self, obj):
        return obj.products.count()
    product_count.short_description = 'Products'
    
    def subcategory_count(self, obj):
        return obj.subcategories.count()
    subcategory_count.short_description = 'Subcategories'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['product_name', 'category', 'sku', 'is_active', 'created_at', 'image_preview']
    list_filter = ['category', 'is_active', 'created_at']
    search_fields = ['product_name', 'sku']
    list_editable = ['is_active']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'created_at'
    
    # Group related fields into tabs
    fieldsets = (
        ('Basic Information', {
            'fields': ('product_name', 'category', 'sku', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    # Multiple inlines for different sections
    inlines = [
        ShortDetailInline,
        ProductMinUnitInline,
        ProductMaxUnitInline,
        ProductDiscountInline,
        ProductColorInline,
        ProductSizeInline,
        ProductHeadingInline,
        ProductPointInline,
        ProductFacilityInline,
        DeliveryFacilityInline,
        ProductShapeInline,
        ProductTechnologyInline,
        ProductImageInline,
        ProductFaqInline,
        ProductRatingInline,
        DeliveryMethodInline,
        ProductMainDescriptionHeadingInline,
    ]
    
    def image_preview(self, obj):
        first_image = obj.images.first()
        if first_image and first_image.image:
            return format_html('<img src="{}" width="50" height="50" />', first_image.image.url)
        return "No Image"
    image_preview.short_description = 'Image'


# Register simple models with minimal configuration
@admin.register(ShortDetail)
class ShortDetailAdmin(admin.ModelAdmin):
    list_display = ['product', 'short_text_preview']
    list_filter = ['product']
    search_fields = ['short_text', 'product__product_name']
    
    def short_text_preview(self, obj):
        return obj.short_text[:50] + '...' if len(obj.short_text) > 50 else obj.short_text
    short_text_preview.short_description = 'Short Text'


@admin.register(ProductMinUnit)
class ProductMinUnitAdmin(admin.ModelAdmin):
    list_display = ['product', 'unit_name', 'unit_price']
    list_filter = ['product']
    search_fields = ['unit_name', 'product__product_name']


@admin.register(ProductMaxUnit)
class ProductMaxUnitAdmin(admin.ModelAdmin):
    list_display = ['product', 'unit_name']
    list_filter = ['product']
    search_fields = ['unit_name', 'product__product_name']


@admin.register(ProductDiscount)
class ProductDiscountAdmin(admin.ModelAdmin):
    list_display = ['product', 'number_of_units', 'discount_percentage']
    list_filter = ['product']
    search_fields = ['product__product_name']


@admin.register(ProductColor)
class ProductColorAdmin(admin.ModelAdmin):
    list_display = ['product', 'color']
    list_filter = ['product']
    search_fields = ['color', 'product__product_name']


@admin.register(ProductSize)
class ProductSizeAdmin(admin.ModelAdmin):
    list_display = ['product', 'size']
    list_filter = ['product']
    search_fields = ['size', 'product__product_name']


@admin.register(ProductHeading)
class ProductHeadingAdmin(admin.ModelAdmin):
    list_display = ['product', 'heading_preview']
    list_filter = ['product']
    search_fields = ['heading', 'product__product_name']
    
    def heading_preview(self, obj):
        return obj.heading[:50] + '...' if obj.heading and len(obj.heading) > 50 else obj.heading
    heading_preview.short_description = 'Heading'


@admin.register(ProductPoint)
class ProductPointAdmin(admin.ModelAdmin):
    list_display = ['product', 'point_preview']
    list_filter = ['product']
    search_fields = ['point', 'product__product_name']
    
    def point_preview(self, obj):
        return obj.point[:50] + '...' if len(obj.point) > 50 else obj.point
    point_preview.short_description = 'Point'


@admin.register(ProductFacility)
class ProductFacilityAdmin(admin.ModelAdmin):
    list_display = ['product', 'facility_key', 'facility_preview']
    list_filter = ['product']
    search_fields = ['facility', 'facility_key', 'product__product_name']
    
    def facility_preview(self, obj):
        return obj.facility[:50] + '...' if obj.facility and len(obj.facility) > 50 else obj.facility
    facility_preview.short_description = 'Facility'


@admin.register(DeliveryFacility)
class DeliveryFacilityAdmin(admin.ModelAdmin):
    list_display = ['product', 'delivery_facility_preview']
    list_filter = ['product']
    search_fields = ['delivery_facility', 'product__product_name']
    
    def delivery_facility_preview(self, obj):
        return obj.delivery_facility[:50] + '...' if obj.delivery_facility and len(obj.delivery_facility) > 50 else obj.delivery_facility
    delivery_facility_preview.short_description = 'Delivery Facility'


@admin.register(ProductShape)
class ProductShapeAdmin(admin.ModelAdmin):
    list_display = ['product', 'shape_key', 'shape_preview']
    list_filter = ['product']
    search_fields = ['shape', 'shape_key', 'product__product_name']
    
    def shape_preview(self, obj):
        return obj.shape[:50] + '...' if obj.shape and len(obj.shape) > 50 else obj.shape
    shape_preview.short_description = 'Shape'


@admin.register(ProductTechnology)
class ProductTechnologyAdmin(admin.ModelAdmin):
    list_display = ['product', 'technology_key', 'technology_preview']
    list_filter = ['product']
    search_fields = ['technology', 'technology_key', 'product__product_name']
    
    def technology_preview(self, obj):
        return obj.technology[:50] + '...' if obj.technology and len(obj.technology) > 50 else obj.technology
    technology_preview.short_description = 'Technology'


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'image_preview']
    list_filter = ['product']
    search_fields = ['product__product_name']
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" />', obj.image.url)
        return "No Image"
    image_preview.short_description = 'Image'


@admin.register(ProductMainDescriptionHeading)
class ProductMainDescriptionHeadingAdmin(admin.ModelAdmin):
    list_display = ['product', 'heading_preview']
    list_filter = ['product']
    search_fields = ['heading', 'product__product_name']
    
    def heading_preview(self, obj):
        return obj.heading[:50] + '...' if obj.heading and len(obj.heading) > 50 else obj.heading
    heading_preview.short_description = 'Heading'


@admin.register(ProductMainDescriptionSubHeading)
class ProductMainDescriptionSubHeadingAdmin(admin.ModelAdmin):
    list_display = ['main_heading', 'sub_heading_preview']
    list_filter = ['main_heading__product']
    search_fields = ['sub_heading', 'main_heading__heading']
    
    def sub_heading_preview(self, obj):
        return obj.sub_heading[:50] + '...' if len(obj.sub_heading) > 50 else obj.sub_heading
    sub_heading_preview.short_description = 'Sub Heading'


@admin.register(SubHeadingPoint)
class SubHeadingPointAdmin(admin.ModelAdmin):
    list_display = ['subheading', 'point_text_preview']
    list_filter = ['subheading__main_heading__product']
    search_fields = ['point_text']
    
    def point_text_preview(self, obj):
        return obj.point_text[:50] + '...' if len(obj.point_text) > 50 else obj.point_text
    point_text_preview.short_description = 'Point'


@admin.register(MainHeadingPoint)
class MainHeadingPointAdmin(admin.ModelAdmin):
    list_display = ['main_heading', 'heading_point_preview']
    list_filter = ['main_heading__product']
    search_fields = ['heading_point']
    
    def heading_point_preview(self, obj):
        return obj.heading_point[:50] + '...' if len(obj.heading_point) > 50 else obj.heading_point
    heading_point_preview.short_description = 'Heading Point'


@admin.register(ProductMainDescriptionImage)
class ProductMainDescriptionImageAdmin(admin.ModelAdmin):
    list_display = ['main_heading', 'image_preview']
    list_filter = ['main_heading__product']
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" />', obj.image.url)
        return "No Image"
    image_preview.short_description = 'Image'


@admin.register(ProductFaq)
class ProductFaqAdmin(admin.ModelAdmin):
    list_display = ['product', 'question_preview', 'answer_preview']
    list_filter = ['product']
    search_fields = ['question', 'answer', 'product__product_name']
    
    def question_preview(self, obj):
        return obj.question[:50] + '...' if obj.question and len(obj.question) > 50 else obj.question
    question_preview.short_description = 'Question'
    
    def answer_preview(self, obj):
        return obj.answer[:50] + '...' if obj.answer and len(obj.answer) > 50 else obj.answer
    answer_preview.short_description = 'Answer'


@admin.register(ProductRating)
class ProductRatingAdmin(admin.ModelAdmin):
    list_display = ['product', 'rating', 'comment_preview', 'created_at']
    list_filter = ['product', 'rating', 'created_at']
    search_fields = ['comment', 'product__product_name']
    readonly_fields = ['created_at']
    
    def comment_preview(self, obj):
        return obj.comment[:50] + '...' if obj.comment and len(obj.comment) > 50 else obj.comment
    comment_preview.short_description = 'Comment'


@admin.register(DeliveryMethod)
class DeliveryMethodAdmin(admin.ModelAdmin):
    list_display = ['product', 'delivery_type_display']
    list_filter = ['product', 'delivery_type']
    search_fields = ['product__product_name']
    
    def delivery_type_display(self, obj):
        return obj.get_delivery_type_display()
    delivery_type_display.short_description = 'Delivery Type'


# Custom Admin Site Configuration
class MyAdminSite(admin.AdminSite):
    site_header = "Product Management System"
    site_title = "Product Admin"
    index_title = "Welcome to Product Management Portal"


# If you want to use custom admin site, uncomment below and update settings.py
# admin_site = MyAdminSite(name='myadmin')
# admin.site = admin_site

