from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()

# Register all viewsets
router.register(r'categories', views.CategoryViewSet)
router.register(r'products', views.ProductViewSet)
router.register(r'short-details', views.ShortDetailViewSet)
router.register(r'min-units', views.ProductMinUnitViewSet)
router.register(r'max-units', views.ProductMaxUnitViewSet)
router.register(r'discounts', views.ProductDiscountViewSet)
router.register(r'colors', views.ProductColorViewSet)
router.register(r'sizes', views.ProductSizeViewSet)
router.register(r'headings', views.ProductHeadingViewSet)
router.register(r'points', views.ProductPointViewSet)
router.register(r'facilities', views.ProductFacilityViewSet)
router.register(r'delivery-facilities', views.DeliveryFacilityViewSet)
router.register(r'shapes', views.ProductShapeViewSet)
router.register(r'technologies', views.ProductTechnologyViewSet)
router.register(r'product-images', views.ProductImageViewSet)
router.register(r'main-description-headings', views.ProductMainDescriptionHeadingViewSet)
router.register(r'faqs', views.ProductFaqViewSet)
router.register(r'ratings', views.ProductRatingViewSet)
router.register(r'delivery-methods', views.DeliveryMethodViewSet)

urlpatterns = [
    # Main router URLs
    path('', include(router.urls)),
    
    # Category products
    path('category/<int:category_id>/products/', 
         views.CategoryProductsAPIView.as_view(), 
         name='category-products'),
    
    # Product complete details
    path('product/<int:id>/complete-details/', 
         views.ProductCompleteDetailsAPIView.as_view(), 
         name='product-complete-details'),
    
    # Unit pricing endpoints
    path('product/<int:pk>/unit-pricing/', 
         views.ProductViewSet.as_view({'get': 'unit_pricing'}), 
         name='product-unit-pricing'),
    
    path('product/<int:product_id>/all-units/', 
         views.get_product_all_units, 
         name='product-all-units'),
    
    # Alternative URLs
    path('product/<int:pk>/', 
         views.ProductViewSet.as_view({'get': 'retrieve'}), 
         name='product-detail'),
    
    path('product/<int:pk>/full-details/', 
         views.ProductViewSet.as_view({'get': 'full_details'}), 
         name='product-full-details'),
]

api_urlpatterns = [
    path('api/', include(urlpatterns)),
]