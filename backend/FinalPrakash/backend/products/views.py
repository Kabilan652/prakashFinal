import random
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    parser_classes = (MultiPartParser, FormParser)

    # 🔐 PERMISSIONS
    def get_permissions(self):
        if self.action in ["list", "retrieve", "random", "best"]:
            return [AllowAny()]
        return [IsAuthenticated()]

    # ✅ FIXED QUERYSET (OLD PRODUCTS WILL APPEAR)
    def get_queryset(self):
        qs = Product.objects.all()   # 🔥 IMPORTANT CHANGE

        brand = self.request.query_params.get("brand")
        category = self.request.query_params.get("category")

        if brand and brand.strip():
            qs = qs.filter(brand__iexact=brand.strip())

        if category and category.strip():
            qs = qs.filter(category__iexact=category.strip())

        return qs

    # 🎲 RANDOM PRODUCTS
    @action(detail=False, methods=["get"], url_path="random")
    def random(self, request):
        qs = Product.objects.all()

        category = request.query_params.get("category")
        if category and category.strip():
            qs = qs.filter(category__iexact=category.strip())

        products = list(qs)
        random.shuffle(products)

        serializer = self.get_serializer(products[:10], many=True)
        return Response(serializer.data)

    # ⭐ BEST PRODUCTS
    @action(detail=False, methods=["get"], url_path="best")
    def best(self, request):
        qs = Product.objects.filter(is_best_product=True)

        products = list(qs)
        random.shuffle(products)

        serializer = self.get_serializer(products[:10], many=True)
        return Response(serializer.data)
