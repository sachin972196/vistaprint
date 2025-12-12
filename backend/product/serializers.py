# from rest_framework import serializers
# from .models import *

# class CategorySerializer(serializers.ModelSerializer):
#     subcategories = serializers.SerializerMethodField()
#     parent_name = serializers.CharField(source='parent.name', read_only=True, allow_null=True)
    
#     class Meta:
#         model = Category
#         fields = ['id', 'name', 'parent', 'parent_name', 'subcategories']
    
#     def get_subcategories(self, obj):
#         subcategories = obj.subcategories.all()
#         return CategorySerializer(subcategories, many=True).data if subcategories else []


# class ShortDetailSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ShortDetail
#         fields = ['id', 'short_text']


# class ProductMinUnitSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProductMinUnit
#         fields = ['id', 'unit_name', 'unit_price']


# class ProductMaxUnitSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProductMaxUnit
#         fields = ['id', 'unit_name', 'unit_price']


# class ProductDiscountSerializer(serializers.ModelSerializer):
#     applies_from = serializers.SerializerMethodField()
#     applies_to = serializers.SerializerMethodField()
    
#     class Meta:
#         model = ProductDiscount
#         fields = ['id', 'number_of_units', 'discount_percentage', 'applies_from', 'applies_to']
    
#     def get_applies_from(self, obj):
#         return obj.number_of_units
    
#     def get_applies_to(self, obj):
#         # Get next discount threshold
#         next_discount = obj.product.discounts.filter(
#             number_of_units__gt=obj.number_of_units
#         ).order_by('number_of_units').first()
        
#         if next_discount:
#             return next_discount.number_of_units - 1
#         return '∞'


# class ProductColorSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProductColor
#         fields = ['id', 'color']


# class ProductSizeSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProductSize
#         fields = ['id', 'size']


# class ProductHeadingSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProductHeading
#         fields = ['id', 'heading']


# class ProductPointSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProductPoint
#         fields = ['id', 'point']


# class ProductFacilitySerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProductFacility
#         fields = ['id', 'facility']


# class DeliveryFacilitySerializer(serializers.ModelSerializer):
#     class Meta:
#         model = DeliveryFacility
#         fields = ['id', 'delivery_facility']


# class ProductShapeSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProductShape
#         fields = ['id', 'shape']


# class ProductTechnologySerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProductTechnology
#         fields = ['id', 'technology']


# class ProductImageSerializer(serializers.ModelSerializer):
#     image_url = serializers.SerializerMethodField()
    
#     class Meta:
#         model = ProductImage
#         fields = ['id', 'image', 'image_url']
    
#     def get_image_url(self, obj):
#         if obj.image:
#             return obj.image.url
#         return None


# class SubHeadingPointSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = SubHeadingPoint
#         fields = ['id', 'point_text']


# class ProductMainDescriptionSubHeadingSerializer(serializers.ModelSerializer):
#     points = SubHeadingPointSerializer(many=True, read_only=True)
    
#     class Meta:
#         model = ProductMainDescriptionSubHeading
#         fields = ['id', 'sub_heading', 'points']


# class MainHeadingPointSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = MainHeadingPoint
#         fields = ['id', 'heading_point']


# class ProductMainDescriptionImageSerializer(serializers.ModelSerializer):
#     image_url = serializers.SerializerMethodField()
    
#     class Meta:
#         model = ProductMainDescriptionImage
#         fields = ['id', 'image', 'image_url']
    
#     def get_image_url(self, obj):
#         if obj.image:
#             return obj.image.url
#         return None


# class ProductMainDescriptionHeadingSerializer(serializers.ModelSerializer):
#     subheadings = ProductMainDescriptionSubHeadingSerializer(many=True, read_only=True)
#     heading_points = MainHeadingPointSerializer(many=True, read_only=True)
#     images = ProductMainDescriptionImageSerializer(many=True, read_only=True)
    
#     class Meta:
#         model = ProductMainDescriptionHeading
#         fields = ['id', 'heading', 'subheadings', 'heading_points', 'images']


# class ProductFaqSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProductFaq
#         fields = ['id', 'question', 'answer']


# class ProductRatingSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProductRating
#         fields = ['id', 'comment', 'rating', 'created_at']


# class DeliveryMethodSerializer(serializers.ModelSerializer):
#     delivery_type_display = serializers.CharField(source='get_delivery_type_display', read_only=True)
    
#     class Meta:
#         model = DeliveryMethod
#         fields = ['id', 'delivery_type', 'delivery_type_display']


# # Unit Pricing Serializer
# class UnitPriceDetailSerializer(serializers.Serializer):
#     unit = serializers.IntegerField()
#     base_price = serializers.DecimalField(max_digits=10, decimal_places=2)
#     discount_percentage = serializers.DecimalField(max_digits=5, decimal_places=2)
#     discounted_price = serializers.DecimalField(max_digits=10, decimal_places=2)
#     price_per_unit = serializers.DecimalField(max_digits=10, decimal_places=2)
#     savings = serializers.DecimalField(max_digits=10, decimal_places=2)
#     is_discount_start = serializers.BooleanField(default=False)


# class ProductUnitPricingSerializer(serializers.Serializer):
#     product_id = serializers.IntegerField()
#     product_name = serializers.CharField()
#     min_unit = ProductMinUnitSerializer()
#     max_unit = ProductMaxUnitSerializer()
#     discounts = ProductDiscountSerializer(many=True)
#     all_units = UnitPriceDetailSerializer(many=True)
#     best_deal = serializers.DictField()


# # Main Product Serializer with ALL details
# class ProductDetailSerializer(serializers.ModelSerializer):
#     category = CategorySerializer(read_only=True)
#     category_id = serializers.PrimaryKeyRelatedField(
#         queryset=Category.objects.all(),
#         source='category',
#         write_only=True,
#         allow_null=True
#     )
    
#     # Related fields
#     short_details = ShortDetailSerializer(many=True, read_only=True)
#     min_units = ProductMinUnitSerializer(many=True, read_only=True)
#     max_units = ProductMaxUnitSerializer(many=True, read_only=True)
#     discounts = ProductDiscountSerializer(many=True, read_only=True)
#     colors = ProductColorSerializer(many=True, read_only=True)
#     sizes = ProductSizeSerializer(many=True, read_only=True)
#     headings = ProductHeadingSerializer(many=True, read_only=True)
#     points = ProductPointSerializer(many=True, read_only=True)
#     facilities = ProductFacilitySerializer(many=True, read_only=True)
#     delivery_facilities = DeliveryFacilitySerializer(many=True, read_only=True)
#     shapes = ProductShapeSerializer(many=True, read_only=True)
#     technologies = ProductTechnologySerializer(many=True, read_only=True)
#     images = ProductImageSerializer(many=True, read_only=True)
#     main_description_headings = ProductMainDescriptionHeadingSerializer(many=True, read_only=True)
#     faqs = ProductFaqSerializer(many=True, read_only=True)
#     ratings = ProductRatingSerializer(many=True, read_only=True)
#     delivery_methods = DeliveryMethodSerializer(many=True, read_only=True)
    
#     # Calculated fields
#     average_rating = serializers.SerializerMethodField()
#     discount_price = serializers.SerializerMethodField()
    
#     class Meta:
#         model = Product
#         fields = [
#             'id', 'product_name', 'category', 'category_id', 'sku', 'is_active',
#             'created_at', 'updated_at',
#             'short_details', 'min_units', 'max_units', 'discounts',
#             'colors', 'sizes', 'headings', 'points', 'facilities',
#             'delivery_facilities', 'shapes', 'technologies', 'images',
#             'main_description_headings', 'faqs', 'ratings', 'delivery_methods',
#             'average_rating', 'discount_price'
#         ]
#         read_only_fields = ['created_at', 'updated_at']
    
#     def get_average_rating(self, obj):
#         ratings = obj.ratings.all()
#         if ratings:
#             return sum(r.rating for r in ratings) / len(ratings)
#         return 0
    
#     def get_discount_price(self, obj):
#         min_unit = obj.min_units.first()
#         if min_unit:
#             return min_unit.unit_price
#         return 0


# # Simple Product List Serializer
# class ProductListSerializer(serializers.ModelSerializer):
#     category_name = serializers.CharField(source='category.name', read_only=True)
#     min_price = serializers.SerializerMethodField()
#     thumbnail = serializers.SerializerMethodField()
    
#     class Meta:
#         model = Product
#         fields = ['id', 'product_name', 'category', 'category_name', 
#                  'sku', 'is_active', 'min_price', 'thumbnail']
    
#     def get_min_price(self, obj):
#         min_unit = obj.min_units.first()
#         return min_unit.unit_price if min_unit else 0
    
#     def get_thumbnail(self, obj):
#         image = obj.images.first()
#         if image:
#             return image.image.url
#         return None


# # Category with Products Serializer
# class CategoryWithProductsSerializer(serializers.ModelSerializer):
#     products = ProductListSerializer(many=True, read_only=True)
    
#     class Meta:
#         model = Category
#         fields = ['id', 'name', 'products']


from rest_framework import serializers
from .models import *

class CategorySerializer(serializers.ModelSerializer):
    subcategories = serializers.SerializerMethodField()
    parent_name = serializers.CharField(source='parent.name', read_only=True, allow_null=True)
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'parent', 'parent_name', 'subcategories']
    
    def get_subcategories(self, obj):
        subcategories = obj.subcategories.all()
        return CategorySerializer(subcategories, many=True).data if subcategories else []


class ShortDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShortDetail
        fields = ['id', 'short_text']


class ProductMinUnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductMinUnit
        fields = ['id', 'unit_name', 'unit_price']


class ProductMaxUnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductMaxUnit
        fields = ['id', 'unit_name']  # Removed unit_price field


class ProductDiscountSerializer(serializers.ModelSerializer):
    applies_from = serializers.SerializerMethodField()
    applies_to = serializers.SerializerMethodField()
    
    class Meta:
        model = ProductDiscount
        fields = ['id', 'number_of_units', 'discount_percentage', 'applies_from', 'applies_to']
    
    def get_applies_from(self, obj):
        return obj.number_of_units
    
    def get_applies_to(self, obj):
        # Get next discount threshold
        next_discount = obj.product.discounts.filter(
            number_of_units__gt=obj.number_of_units
        ).order_by('number_of_units').first()
        
        if next_discount:
            return next_discount.number_of_units - 1
        return None


class ProductColorSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductColor
        fields = ['id', 'color']


class ProductSizeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductSize
        fields = ['id', 'size']


class ProductHeadingSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductHeading
        fields = ['id', 'heading']


class ProductPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductPoint
        fields = ['id', 'point']


class ProductFacilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductFacility
        fields = ['id', 'facility']


class DeliveryFacilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = DeliveryFacility
        fields = ['id', 'delivery_facility']


class ProductShapeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductShape
        fields = ['id', 'shape']


class ProductTechnologySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductTechnology
        fields = ['id', 'technology']


class ProductImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'image_url']
    
    def get_image_url(self, obj):
        if obj.image:
            return obj.image.url
        return None


class SubHeadingPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubHeadingPoint
        fields = ['id', 'point_text']


class ProductMainDescriptionSubHeadingSerializer(serializers.ModelSerializer):
    points = SubHeadingPointSerializer(many=True, read_only=True)
    
    class Meta:
        model = ProductMainDescriptionSubHeading
        fields = ['id', 'sub_heading', 'points']


class MainHeadingPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = MainHeadingPoint
        fields = ['id', 'heading_point']


class ProductMainDescriptionImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = ProductMainDescriptionImage
        fields = ['id', 'image', 'image_url']
    
    def get_image_url(self, obj):
        if obj.image:
            return obj.image.url
        return None


class ProductMainDescriptionHeadingSerializer(serializers.ModelSerializer):
    subheadings = ProductMainDescriptionSubHeadingSerializer(many=True, read_only=True)
    heading_points = MainHeadingPointSerializer(many=True, read_only=True)
    images = ProductMainDescriptionImageSerializer(many=True, read_only=True)
    
    class Meta:
        model = ProductMainDescriptionHeading
        fields = ['id', 'heading', 'subheadings', 'heading_points', 'images']


class ProductFaqSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductFaq
        fields = ['id', 'question', 'answer']


class ProductRatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductRating
        fields = ['id', 'comment', 'rating', 'created_at']


class DeliveryMethodSerializer(serializers.ModelSerializer):
    delivery_type_display = serializers.CharField(source='get_delivery_type_display', read_only=True)
    
    class Meta:
        model = DeliveryMethod
        fields = ['id', 'delivery_type', 'delivery_type_display']


# Unit Pricing Serializer
class UnitPriceDetailSerializer(serializers.Serializer):
    unit = serializers.IntegerField()
    base_price = serializers.DecimalField(max_digits=10, decimal_places=2)
    discount_percentage = serializers.DecimalField(max_digits=5, decimal_places=2)
    discounted_price = serializers.DecimalField(max_digits=10, decimal_places=2)
    price_per_unit = serializers.DecimalField(max_digits=10, decimal_places=2)
    savings = serializers.DecimalField(max_digits=10, decimal_places=2)
    is_discount_start = serializers.BooleanField(default=False)


class ProductUnitPricingSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    product_name = serializers.CharField()
    min_unit = ProductMinUnitSerializer()
    max_unit = ProductMaxUnitSerializer()
    discounts = ProductDiscountSerializer(many=True)
    all_units = UnitPriceDetailSerializer(many=True)
    best_deal = serializers.DictField()


# Main Product Serializer with ALL details
class ProductDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True,
        allow_null=True
    )
    
    # Related fields
    short_details = ShortDetailSerializer(many=True, read_only=True)
    min_units = ProductMinUnitSerializer(many=True, read_only=True)
    max_units = ProductMaxUnitSerializer(many=True, read_only=True)  # Now without price
    discounts = ProductDiscountSerializer(many=True, read_only=True)
    colors = ProductColorSerializer(many=True, read_only=True)
    sizes = ProductSizeSerializer(many=True, read_only=True)
    headings = ProductHeadingSerializer(many=True, read_only=True)
    points = ProductPointSerializer(many=True, read_only=True)
    facilities = ProductFacilitySerializer(many=True, read_only=True)
    delivery_facilities = DeliveryFacilitySerializer(many=True, read_only=True)
    shapes = ProductShapeSerializer(many=True, read_only=True)
    technologies = ProductTechnologySerializer(many=True, read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    main_description_headings = ProductMainDescriptionHeadingSerializer(many=True, read_only=True)
    faqs = ProductFaqSerializer(many=True, read_only=True)
    ratings = ProductRatingSerializer(many=True, read_only=True)
    delivery_methods = DeliveryMethodSerializer(many=True, read_only=True)
    
    # Calculated fields
    average_rating = serializers.SerializerMethodField()
    discount_price = serializers.SerializerMethodField()
    unit_pricing_summary = serializers.SerializerMethodField()
    
    class Meta:
        model = Product
        fields = [
            'id', 'product_name', 'category', 'category_id', 'sku', 'is_active',
            'created_at', 'updated_at',
            'short_details', 'min_units', 'max_units', 'discounts',
            'colors', 'sizes', 'headings', 'points', 'facilities',
            'delivery_facilities', 'shapes', 'technologies', 'images',
            'main_description_headings', 'faqs', 'ratings', 'delivery_methods',
            'average_rating', 'discount_price', 'unit_pricing_summary'
        ]
        read_only_fields = ['created_at', 'updated_at']
    
    def get_average_rating(self, obj):
        ratings = obj.ratings.all()
        if ratings:
            return sum(r.rating for r in ratings) / len(ratings)
        return 0
    
    def get_discount_price(self, obj):
        min_unit = obj.min_units.first()
        if min_unit:
            return min_unit.unit_price
        return 0
    
    def get_unit_pricing_summary(self, obj):
        min_unit = obj.min_units.first()
        max_unit = obj.max_units.first()
        if min_unit and max_unit:
            return {
                'min_unit_price': min_unit.unit_price,
                'min_unit_name': min_unit.unit_name,
                'max_unit_name': max_unit.unit_name  # No max price anymore
            }
        return None


# Simple Product List Serializer
class ProductListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    min_price = serializers.SerializerMethodField()
    thumbnail = serializers.SerializerMethodField()
    
    class Meta:
        model = Product
        fields = ['id', 'product_name', 'category', 'category_name', 
                 'sku', 'is_active', 'min_price', 'thumbnail']
    
    def get_min_price(self, obj):
        min_unit = obj.min_units.first()
        return min_unit.unit_price if min_unit else 0
    
    def get_thumbnail(self, obj):
        image = obj.images.first()
        if image:
            return image.image.url
        return None


# Category with Products Serializer
class CategoryWithProductsSerializer(serializers.ModelSerializer):
    products = ProductListSerializer(many=True, read_only=True)
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'products']

class CategoryWithProductsSerializers(serializers.ModelSerializer):
    """Serializer for category with all subcategories and products"""
    subcategories = serializers.SerializerMethodField()
    products = serializers.SerializerMethodField()
    parent_name = serializers.CharField(source='parent.name', read_only=True, allow_null=True)
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'parent', 'parent_name', 'subcategories', 'products']
    
    def get_subcategories(self, obj):
        """Get all nested subcategories recursively"""
        subcategories = obj.subcategories.all()
        if subcategories:
            return CategoryWithProductsSerializer(subcategories, many=True).data
        return []
    
    def get_products(self, obj):
        """Get all products for this specific category only (not from subcategories)"""
        products = obj.products.filter(is_active=True)
        return ProductListSerializer(products, many=True).data