from rest_framework import serializers
from .models import Koushol, KagojerTukra, KajKabor, Bondhu

class KousholSerializer(serializers.ModelSerializer):
    class Meta:
        model = Koushol
        fields = ['id', 'naam', 'shotti']

class KagojerTukraSerializer(serializers.ModelSerializer):
    class Meta:
        model = KagojerTukra
        fields = '__all__'

class KajKaborSerializer(serializers.ModelSerializer):
    class Meta:
        model = KajKabor
        fields = '__all__'

class BondhuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bondhu
        fields = '__all__'
# todo: remove this file maybe? 😜
