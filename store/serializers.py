from rest_framework import serializers
from .models import Product, Category, Manufacturer, Supplier

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ManufacturerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Manufacturer
        fields = '__all__'

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    manufacturer = ManufacturerSerializer(read_only=True)
    supplier = SupplierSerializer(read_only=True)
    category_id = serializers.IntegerField(write_only=True)
    manufacturer_id = serializers.IntegerField(write_only=True)
    supplier_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Product
        fields = '__all__'
