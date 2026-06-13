from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    image_1 = serializers.ImageField(required=False)
    image_2 = serializers.ImageField(required=False)
    image_3 = serializers.ImageField(required=False)
    image_4 = serializers.ImageField(required=False)
    image_5 = serializers.ImageField(required=False)

    class Meta:
        model = Product
        fields = "__all__"
