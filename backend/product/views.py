# from rest_framework import viewsets, generics, status
# from rest_framework.response import Response
# from rest_framework.decorators import action
# from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny
# from django.shortcuts import get_object_or_404
# from django.db.models import Q
# from .models import *
# from .serializers import *

# # Category Views
# class CategoryViewSet(viewsets.ModelViewSet):
#     queryset = Category.objects.filter(parent__isnull=True)  # Top-level categories
#     serializer_class = CategorySerializer
#     permission_classes = [AllowAny]
    
#     def get_queryset(self):
#         queryset = Category.objects.all()
#         # Filter by parent if specified
#         parent_id = self.request.query_params.get('parent')
#         if parent_id:
#             queryset = queryset.filter(parent_id=parent_id)
#         else:
#             # Default: show top-level categories
#             queryset = queryset.filter(parent__isnull=True)
#         return queryset
    
#     @action(detail=True, methods=['get'])
#     def products(self, request, pk=None):
#         """Get all products for a specific category including subcategories"""
#         category = self.get_object()
        
#         # Get all subcategory IDs including current category
#         def get_all_subcategory_ids(cat):
#             ids = [cat.id]
#             for subcat in cat.subcategories.all():
#                 ids.extend(get_all_subcategory_ids(subcat))
#             return ids
        
#         all_category_ids = get_all_subcategory_ids(category)
        
#         # Get products from all these categories
#         products = Product.objects.filter(category_id__in=all_category_ids, is_active=True)
#         serializer = ProductListSerializer(products, many=True)
#         return Response(serializer.data)


# # Product Views
# class ProductViewSet(viewsets.ModelViewSet):
#     queryset = Product.objects.filter(is_active=True)
#     serializer_class = ProductDetailSerializer
#     permission_classes = [AllowAny]
    
#     def get_serializer_class(self):
#         if self.action == 'list':
#             return ProductListSerializer
#         return ProductDetailSerializer
    
#     def get_queryset(self):
#         queryset = Product.objects.filter(is_active=True)
        
#         # Filter by category
#         category_id = self.request.query_params.get('category')
#         if category_id:
#             queryset = queryset.filter(category_id=category_id)
        
#         # Search by product name
#         search = self.request.query_params.get('search')
#         if search:
#             queryset = queryset.filter(product_name__icontains=search)
        
#         # Filter by price range
#         min_price = self.request.query_params.get('min_price')
#         max_price = self.request.query_params.get('max_price')
#         if min_price:
#             queryset = queryset.filter(min_units__unit_price__gte=min_price)
#         if max_price:
#             queryset = queryset.filter(min_units__unit_price__lte=max_price)
        
#         return queryset.distinct()
    
#     @action(detail=True, methods=['get'])
#     def full_details(self, request, pk=None):
#         """Get complete product details"""
#         product = self.get_object()
#         serializer = ProductDetailSerializer(product)
#         return Response(serializer.data)
    
#     @action(detail=True, methods=['post'])
#     def add_rating(self, request, pk=None):
#         """Add rating to product"""
#         product = self.get_object()
#         serializer = ProductRatingSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(product=product)
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# # API View to get category products (your specific requirement)
# class CategoryProductsAPIView(generics.ListAPIView):
#     """Get all products for a category including its subcategories"""
#     serializer_class = ProductListSerializer
#     permission_classes = [AllowAny]
    
#     def get_queryset(self):
#         category_id = self.kwargs.get('category_id')
        
#         # Get category or return 404
#         category = get_object_or_404(Category, id=category_id)
        
#         # Get all subcategory IDs
#         def get_all_subcategory_ids(cat):
#             ids = [cat.id]
#             for subcat in cat.subcategories.all():
#                 ids.extend(get_all_subcategory_ids(subcat))
#             return ids
        
#         all_category_ids = get_all_subcategory_ids(category)
        
#         # Return active products from all these categories
#         return Product.objects.filter(
#             category_id__in=all_category_ids,
#             is_active=True
#         ).distinct()


# # API View to get complete product details (your specific requirement)
# class ProductCompleteDetailsAPIView(generics.RetrieveAPIView):
#     """Get complete product details by ID"""
#     queryset = Product.objects.all()
#     serializer_class = ProductDetailSerializer
#     permission_classes = [AllowAny]
#     lookup_field = 'id'
    
#     def retrieve(self, request, *args, **kwargs):
#         instance = self.get_object()
#         serializer = self.get_serializer(instance)
#         return Response(serializer.data)


# # Views for all related models
# class ShortDetailViewSet(viewsets.ModelViewSet):
#     queryset = ShortDetail.objects.all()
#     serializer_class = ShortDetailSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductMinUnitViewSet(viewsets.ModelViewSet):
#     queryset = ProductMinUnit.objects.all()
#     serializer_class = ProductMinUnitSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductMaxUnitViewSet(viewsets.ModelViewSet):
#     queryset = ProductMaxUnit.objects.all()
#     serializer_class = ProductMaxUnitSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductDiscountViewSet(viewsets.ModelViewSet):
#     queryset = ProductDiscount.objects.all()
#     serializer_class = ProductDiscountSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductColorViewSet(viewsets.ModelViewSet):
#     queryset = ProductColor.objects.all()
#     serializer_class = ProductColorSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductSizeViewSet(viewsets.ModelViewSet):
#     queryset = ProductSize.objects.all()
#     serializer_class = ProductSizeSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductHeadingViewSet(viewsets.ModelViewSet):
#     queryset = ProductHeading.objects.all()
#     serializer_class = ProductHeadingSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductPointViewSet(viewsets.ModelViewSet):
#     queryset = ProductPoint.objects.all()
#     serializer_class = ProductPointSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductFacilityViewSet(viewsets.ModelViewSet):
#     queryset = ProductFacility.objects.all()
#     serializer_class = ProductFacilitySerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class DeliveryFacilityViewSet(viewsets.ModelViewSet):
#     queryset = DeliveryFacility.objects.all()
#     serializer_class = DeliveryFacilitySerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductShapeViewSet(viewsets.ModelViewSet):
#     queryset = ProductShape.objects.all()
#     serializer_class = ProductShapeSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductTechnologyViewSet(viewsets.ModelViewSet):
#     queryset = ProductTechnology.objects.all()
#     serializer_class = ProductTechnologySerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductImageViewSet(viewsets.ModelViewSet):
#     queryset = ProductImage.objects.all()
#     serializer_class = ProductImageSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductMainDescriptionHeadingViewSet(viewsets.ModelViewSet):
#     queryset = ProductMainDescriptionHeading.objects.all()
#     serializer_class = ProductMainDescriptionHeadingSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductFaqViewSet(viewsets.ModelViewSet):
#     queryset = ProductFaq.objects.all()
#     serializer_class = ProductFaqSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class ProductRatingViewSet(viewsets.ModelViewSet):
#     queryset = ProductRating.objects.all()
#     serializer_class = ProductRatingSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]


# class DeliveryMethodViewSet(viewsets.ModelViewSet):
#     queryset = DeliveryMethod.objects.all()
#     serializer_class = DeliveryMethodSerializer
#     permission_classes = [IsAuthenticatedOrReadOnly]

from rest_framework import viewsets, generics, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, action
from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny
from django.shortcuts import get_object_or_404
from django.db.models import Q
from decimal import Decimal
from .models import *
from .serializers import *

# Helper function to get max unit count from ProductMaxUnit table
def get_max_unit_count_from_max_unit_table(product):
    """
    Extract max unit count from ProductMaxUnit.unit_name field
    Example: "100 pieces" → 100, "50 kg" → 50
    """
    max_unit_obj = product.max_units.first()
    if not max_unit_obj:
        return 100  # Default fallback
    
    unit_name = max_unit_obj.unit_name
    # Try to extract numeric value from unit_name
    import re
    numbers = re.findall(r'\d+', unit_name)
    if numbers:
        return int(numbers[0])
    
    # If no number found, check common patterns
    if 'pack' in unit_name.lower() or 'dozen' in unit_name.lower():
        return 12
    elif 'carton' in unit_name.lower():
        return 24
    elif 'box' in unit_name.lower():
        return 100  # Common default for boxes
    else:
        return 100  # Default fallback


# Category Views
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.filter(parent__isnull=True)
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        queryset = Category.objects.all()
        parent_id = self.request.query_params.get('parent')
        if parent_id:
            queryset = queryset.filter(parent_id=parent_id)
        else:
            queryset = queryset.filter(parent__isnull=True)
        return queryset
    
    @action(detail=True, methods=['get'])
    def products(self, request, pk=None):
        """Get all products for a specific category including subcategories"""
        category = self.get_object()
        
        def get_all_subcategory_ids(cat):
            ids = [cat.id]
            for subcat in cat.subcategories.all():
                ids.extend(get_all_subcategory_ids(subcat))
            return ids
        
        all_category_ids = get_all_subcategory_ids(category)
        products = Product.objects.filter(category_id__in=all_category_ids, is_active=True)
        serializer = ProductListSerializer(products, many=True)
        return Response(serializer.data)


# Product Views
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductDetailSerializer
    permission_classes = [AllowAny]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ProductListSerializer
        return ProductDetailSerializer
    
    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True)
        
        category_id = self.request.query_params.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        
        search = self.request.query_params.get('search')
        if search:
            queryset = queryset.filter(product_name__icontains=search)
        
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')
        if min_price:
            queryset = queryset.filter(min_units__unit_price__gte=min_price)
        if max_price:
            queryset = queryset.filter(min_units__unit_price__lte=max_price)
        
        return queryset.distinct()
    
    @action(detail=True, methods=['get'])
    def full_details(self, request, pk=None):
        """Get complete product details"""
        product = self.get_object()
        serializer = ProductDetailSerializer(product)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_rating(self, request, pk=None):
        """Add rating to product"""
        product = self.get_object()
        serializer = ProductRatingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(product=product)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get'])
    def unit_pricing(self, request, pk=None):
        """
        Get all units from min to max with continuous discounts
        Max unit count is dynamically taken from ProductMaxUnit table
        """
        product = self.get_object()
        
        # Get min unit (has price) and max unit (only has unit_name)
        min_unit_obj = product.min_units.first()
        max_unit_obj = product.max_units.first()
        
        if not min_unit_obj:
            return Response({"error": "Min unit not configured"}, status=400)
        
        if not max_unit_obj:
            return Response({"error": "Max unit not configured"}, status=400)
        
        # Get base price from min unit
        base_price_per_unit = min_unit_obj.unit_price
        
        # Get max unit count from max_unit table
        max_unit_count = get_max_unit_count_from_max_unit_table(product)
        
        # Get all discounts sorted by unit threshold
        discounts = list(product.discounts.all().order_by('number_of_units'))
        
        # Calculate price for each unit from 1 to max_unit_count
        all_units_data = []
        best_deal = None
        best_price_per_unit = Decimal('999999999')
        
        for unit in range(1, max_unit_count + 1):
            # Find applicable discount for this unit
            applicable_discount = Decimal('0')
            is_discount_start = False
            
            # Check which discount applies to this unit
            for discount in discounts:
                if unit == discount.number_of_units:
                    applicable_discount = discount.discount_percentage
                    is_discount_start = True
                    break
                elif unit > discount.number_of_units:
                    # Continue with the last applicable discount
                    applicable_discount = discount.discount_percentage
                else:
                    break
            
            # Calculate prices
            total_base_price = base_price_per_unit * unit
            discount_amount = (total_base_price * applicable_discount) / Decimal('100')
            discounted_price = total_base_price - discount_amount
            price_per_unit = discounted_price / unit
            savings = discount_amount
            
            unit_data = {
                'unit': unit,
                'base_price': float(total_base_price),
                'discount_percentage': float(applicable_discount),
                'discounted_price': float(discounted_price),
                'price_per_unit': float(price_per_unit),
                'savings': float(savings),
                'is_discount_start': is_discount_start
            }
            
            all_units_data.append(unit_data)
            
            # Find best deal (lowest price per unit)
            if price_per_unit < best_price_per_unit:
                best_price_per_unit = price_per_unit
                best_deal = unit_data
        
        # Prepare response - max unit serializer no longer has price
        response_data = {
            'product_id': product.id,
            'product_name': product.product_name,
            'min_unit': ProductMinUnitSerializer(min_unit_obj).data,
            'max_unit': ProductMaxUnitSerializer(max_unit_obj).data,
            'max_unit_count': max_unit_count,
            'discounts': ProductDiscountSerializer(discounts, many=True).data,
            'all_units': all_units_data,
            'best_deal': best_deal,
            'pricing_logic': {
                'base_price_per_unit': float(base_price_per_unit),
                'total_units': max_unit_count,
                'min_unit': 1,
                'max_unit': max_unit_count
            }
        }
        
        return Response(response_data)


# Function-based view for unit pricing with dynamic max unit
@api_view(['GET'])
def get_product_all_units(request, product_id):
    """
    Get all units with continuous discounts
    Max unit is dynamically taken from ProductMaxUnit table
    """
    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"}, status=404)
    
    min_unit_obj = product.min_units.first()
    max_unit_obj = product.max_units.first()
    
    if not min_unit_obj:
        return Response({"error": "Min unit not configured"}, status=400)
    
    if not max_unit_obj:
        return Response({"error": "Max unit not configured"}, status=400)
    
    base_price_per_unit = min_unit_obj.unit_price
    
    # Get max unit count from max_unit table
    max_unit_count = get_max_unit_count_from_max_unit_table(product)
    
    # Get discounts sorted
    discounts = list(product.discounts.all().order_by('number_of_units'))
    
    all_units = []
    current_discount = Decimal('0')
    
    for unit in range(1, max_unit_count + 1):
        # Check which discount applies to this unit
        for discount in discounts:
            if unit >= discount.number_of_units:
                current_discount = discount.discount_percentage
        
        # Calculate prices
        total_base = base_price_per_unit * unit
        discount_amt = (total_base * current_discount) / Decimal('100')
        final_price = total_base - discount_amt
        price_per_unit = final_price / unit
        
        unit_data = {
            'unit': unit,
            'base_price': float(total_base),
            'discount_percentage': float(current_discount),
            'discounted_price': float(final_price),
            'price_per_unit': float(price_per_unit),
            'savings': float(discount_amt),
            'is_discount_start': any(d.number_of_units == unit for d in discounts)
        }
        
        all_units.append(unit_data)
    
    # Find best deal
    best_deal = min(all_units, key=lambda x: x['price_per_unit'])
    
    # Calculate discount ranges
    discount_rules = []
    for i, discount in enumerate(discounts):
        from_unit = discount.number_of_units
        to_unit = (discounts[i+1].number_of_units - 1 if i+1 < len(discounts) else max_unit_count)
        discount_rules.append({
            'from_unit': from_unit,
            'to_unit': to_unit,
            'discount_percentage': float(discount.discount_percentage),
            'units_covered': to_unit - from_unit + 1
        })
    
    return Response({
        'product_id': product.id,
        'product_name': product.product_name,
        'min_unit': {
            'unit_name': min_unit_obj.unit_name,
            'unit_price': float(min_unit_obj.unit_price)
        },
        'max_unit': {
            'unit_name': max_unit_obj.unit_name,
            'max_unit_count': max_unit_count
            # No unit_price field anymore
        },
        'base_price_per_unit': float(base_price_per_unit),
        'total_units': max_unit_count,
        'all_units': all_units,
        'best_deal': best_deal,
        'discount_rules': discount_rules,
        'summary': {
            'units_with_discount': len([u for u in all_units if u['discount_percentage'] > 0]),
            'max_discount': max([u['discount_percentage'] for u in all_units]) if all_units else 0,
            'min_price_per_unit': min([u['price_per_unit'] for u in all_units]) if all_units else 0
        }
    })


# API View to get category products
class CategoryProductsAPIView(generics.ListAPIView):
    serializer_class = ProductListSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        category_id = self.kwargs.get('category_id')
        category = get_object_or_404(Category, id=category_id)
        
        def get_all_subcategory_ids(cat):
            ids = [cat.id]
            for subcat in cat.subcategories.all():
                ids.extend(get_all_subcategory_ids(subcat))
            return ids
        
        all_category_ids = get_all_subcategory_ids(category)
        return Product.objects.filter(
            category_id__in=all_category_ids,
            is_active=True
        ).distinct()


# API View to get complete product details
class ProductCompleteDetailsAPIView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductDetailSerializer
    permission_classes = [AllowAny]
    lookup_field = 'id'
    
    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)


# Views for all related models
class ShortDetailViewSet(viewsets.ModelViewSet):
    queryset = ShortDetail.objects.all()
    serializer_class = ShortDetailSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductMinUnitViewSet(viewsets.ModelViewSet):
    queryset = ProductMinUnit.objects.all()
    serializer_class = ProductMinUnitSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductMaxUnitViewSet(viewsets.ModelViewSet):
    queryset = ProductMaxUnit.objects.all()
    serializer_class = ProductMaxUnitSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductDiscountViewSet(viewsets.ModelViewSet):
    queryset = ProductDiscount.objects.all()
    serializer_class = ProductDiscountSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductColorViewSet(viewsets.ModelViewSet):
    queryset = ProductColor.objects.all()
    serializer_class = ProductColorSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductSizeViewSet(viewsets.ModelViewSet):
    queryset = ProductSize.objects.all()
    serializer_class = ProductSizeSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductHeadingViewSet(viewsets.ModelViewSet):
    queryset = ProductHeading.objects.all()
    serializer_class = ProductHeadingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductPointViewSet(viewsets.ModelViewSet):
    queryset = ProductPoint.objects.all()
    serializer_class = ProductPointSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductFacilityViewSet(viewsets.ModelViewSet):
    queryset = ProductFacility.objects.all()
    serializer_class = ProductFacilitySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class DeliveryFacilityViewSet(viewsets.ModelViewSet):
    queryset = DeliveryFacility.objects.all()
    serializer_class = DeliveryFacilitySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductShapeViewSet(viewsets.ModelViewSet):
    queryset = ProductShape.objects.all()
    serializer_class = ProductShapeSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductTechnologyViewSet(viewsets.ModelViewSet):
    queryset = ProductTechnology.objects.all()
    serializer_class = ProductTechnologySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductImageViewSet(viewsets.ModelViewSet):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductMainDescriptionHeadingViewSet(viewsets.ModelViewSet):
    queryset = ProductMainDescriptionHeading.objects.all()
    serializer_class = ProductMainDescriptionHeadingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductFaqViewSet(viewsets.ModelViewSet):
    queryset = ProductFaq.objects.all()
    serializer_class = ProductFaqSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductRatingViewSet(viewsets.ModelViewSet):
    queryset = ProductRating.objects.all()
    serializer_class = ProductRatingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class DeliveryMethodViewSet(viewsets.ModelViewSet):
    queryset = DeliveryMethod.objects.all()
    serializer_class = DeliveryMethodSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]