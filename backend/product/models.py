from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=100)
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='subcategories'
    )

    class Meta:
        verbose_name_plural = "Categories"
        indexes = [models.Index(fields=['name'])]

    def __str__(self):
        return f"{self.parent.name} > {self.name}" if self.parent else self.name


class Product(models.Model):
    product_name = models.CharField(max_length=150)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products'
    )
    sku = models.CharField(max_length=100, blank=True, null=True, unique=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [models.Index(fields=['product_name']), models.Index(fields=['category'])]

    def __str__(self):
        return self.product_name


class ShortDetail(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='short_details'
    )
    short_text = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.product.product_name} - {self.short_text[:40]}"


# Minimum unit and price
class ProductMinUnit(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='min_units'
    )
    unit_name = models.CharField(max_length=100)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.product.product_name} - {self.unit_name} @ {self.unit_price}"


# Maximum unit ONLY - without price
class ProductMaxUnit(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='max_units'
    )
    unit_name = models.CharField(max_length=100)
    # Removed unit_price field as requested
    
    def __str__(self):
        return f"{self.product.product_name} - {self.unit_name}"


# Discount on bulk units
class ProductDiscount(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='discounts'
    )
    number_of_units = models.PositiveIntegerField()
    discount_percentage = models.DecimalField(max_digits=5, decimal_places=2,
                                              validators=[MinValueValidator(0), MaxValueValidator(100)])

    class Meta:
        unique_together = ('product', 'number_of_units')

    def __str__(self):
        return f"{self.product.product_name} - {self.number_of_units} units -> {self.discount_percentage}%"
    

class ProductColor(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='colors'
    )
    color = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return f"{self.product.product_name} - {self.color or 'N/A'}"
    



class ProductSize(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='sizes'
    )
    size = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return f"{self.product.product_name} - {self.size or 'N/A'}"


class ProductHeading(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='headings'
    )
    heading = models.CharField(max_length=1000, blank=True, null=True)

    def __str__(self):
        return f"{self.product.product_name} - {self.heading[:60]}"


class ProductPoint(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='points')
    point = models.TextField()

    def __str__(self):
        return f"{self.product.product_name} - {self.point[:60]}"


class ProductFacility(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='facilities')
    facility_key = models.CharField(max_length=255, blank=True, null=True)
    facility = models.CharField(max_length=1000, blank=True, null=True)

    def __str__(self):
        return f"{self.product.product_name} - {self.facility[:60]}"


class DeliveryFacility(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='delivery_facilities')

    delivery_facility = models.CharField(max_length=500, blank=True, null=True)

    def __str__(self):
        return f"{self.product.product_name} - {self.delivery_facility or 'N/A'}"


class ProductShape(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='shapes')
    shape_key = models.CharField(max_length=255, blank=True, null=True)
    shape = models.CharField(max_length=500, blank=True, null=True)

    def __str__(self):
        return f"{self.product.product_name} - {self.shape or 'N/A'}"


class ProductTechnology(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='technologies')
    technology_key = models.CharField(max_length=255, blank=True, null=True)
    technology = models.CharField(max_length=500, null=True, blank=True)

    def __str__(self):
        return f"{self.product.product_name} - {self.technology or 'N/A'}"


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="product/products_image")

    def __str__(self):
        return f"{self.product.product_name} - image"


# ------------------------
# Product Main Description
# ------------------------
class ProductMainDescriptionHeading(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='main_description_headings'
    )
    heading = models.CharField(max_length=1000, blank=True, null=True)

    def __str__(self):
        return f"{self.product.product_name} - {self.heading or 'Heading'}"


class ProductMainDescriptionSubHeading(models.Model):
    main_heading = models.ForeignKey(
        ProductMainDescriptionHeading,
        on_delete=models.CASCADE,
        related_name="subheadings"
    )
    sub_heading = models.TextField()

    def __str__(self):
        return f"{self.main_heading.product.product_name} - {self.sub_heading[:60]}"


class SubHeadingPoint(models.Model):
    subheading = models.ForeignKey(
        ProductMainDescriptionSubHeading,
        on_delete=models.CASCADE,
        related_name="points"
    )
    point_text = models.TextField()

    def __str__(self):
        return f"{self.subheading.main_heading.product.product_name} - {self.point_text[:60]}"


class MainHeadingPoint(models.Model):
    main_heading = models.ForeignKey(
        ProductMainDescriptionHeading,
        on_delete=models.CASCADE,
        related_name='heading_points'
    )
    heading_point = models.TextField()

    def __str__(self):
        return f"{self.main_heading.product.product_name} - {self.heading_point[:60]}"


class ProductMainDescriptionImage(models.Model):
    main_heading = models.ForeignKey(ProductMainDescriptionHeading, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="product/products_image")

    def __str__(self):
        return f"{self.main_heading.product.product_name} - main image"


class ProductFaq(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='faqs')
    question = models.CharField(max_length=500, null=True, blank=True)
    answer = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.product.product_name} - Q: {self.question or 'N/A'}"


class ProductRating(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="ratings")
    comment = models.CharField(max_length=500, blank=True, null=True)
    rating = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(5)])

    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.product.product_name} - {self.rating}"
    

# Delivery Method 
class DeliveryMethod(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="delivery_methods"
    )

    DELIVERY_CHOICES = (
        ("cod", "Cash on Delivery"),
        ("online", "Online Payment Only"),
        ("both", "Both (COD + Online)"),
    )

    delivery_type = models.CharField(
        max_length=20,
        choices=DELIVERY_CHOICES,
        default="both"
    )

    def __str__(self):
        return f"{self.product.product_name} - {self.get_delivery_type_display()}"