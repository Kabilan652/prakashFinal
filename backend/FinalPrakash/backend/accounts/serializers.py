from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile, UserAddress, Wishlist
from products.models import Product

# 1. USER PROFILE SERIALIZER
# Used for: The User's "My Profile" page
class UserProfileSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source='user.id', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True) # Added email for convenience

    class Meta:
        model = UserProfile
        fields = [
            'user_id', 'email', 'title', 'first_name', 'middle_name', 'last_name',
            'gender', 'mobile', 'dob', 'anniversary'
        ]

# 2. ADMIN USER LIST SERIALIZER (NEW)
# Used for: The Admin Dashboard "Customers" Table
class AdminUserListSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    first_name = serializers.SerializerMethodField()
    middle_name = serializers.SerializerMethodField()
    last_name = serializers.SerializerMethodField()
    gender = serializers.SerializerMethodField()
    mobile = serializers.SerializerMethodField()
    dob = serializers.SerializerMethodField()
    anniversary = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id',
            'email',
            'username',
            'title',
            'first_name',
            'middle_name',
            'last_name',
            'gender',
            'mobile',
            'dob',
            'anniversary'
        ]

    def get_profile(self, obj):
        return getattr(obj, 'userprofile', None)

    def get_title(self, obj):
        return self.get_profile(obj).title if self.get_profile(obj) else ""

    def get_first_name(self, obj):
        return self.get_profile(obj).first_name if self.get_profile(obj) else ""

    def get_middle_name(self, obj):
        return self.get_profile(obj).middle_name if self.get_profile(obj) else ""

    def get_last_name(self, obj):
        return self.get_profile(obj).last_name if self.get_profile(obj) else ""

    def get_gender(self, obj):
        return self.get_profile(obj).gender if self.get_profile(obj) else ""

    def get_mobile(self, obj):
        return self.get_profile(obj).mobile if self.get_profile(obj) else ""

    def get_dob(self, obj):
        return self.get_profile(obj).dob if self.get_profile(obj) else None

    def get_anniversary(self, obj):
        return self.get_profile(obj).anniversary if self.get_profile(obj) else None


# 3. ADDRESS SERIALIZER
class UserAddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserAddress
        fields = "__all__"
        read_only_fields = ["user"]

# 4. REGISTER SERIALIZER
class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

# 5. PRODUCT SERIALIZER
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"

# 6. WHISHLIST SERIALIZER
class WishlistSerializer(serializers.ModelSerializer):
    product_id = serializers.IntegerField(source="product.id", read_only=True)
    product_name = serializers.CharField(source="product.name", read_only=True)
    product_image = serializers.ImageField(source="product.image", read_only=True)
    product_price = serializers.DecimalField(
        source="product.price", max_digits=10, decimal_places=2, read_only=True
    )
    class Meta:
        model = Wishlist
        fields = [
            "id",
            "product_id",
            "product_name",
            "product_image",
            "product_price",
        ]
        read_only_fields = ["user"]

