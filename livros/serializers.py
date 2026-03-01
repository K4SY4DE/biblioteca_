from rest_framework import serializers
from .models import Livro, Autor

class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = '__all__'

class LivroSerializer(serializers.ModelSerializer):

    data_pub = serializers.DateField(write_only=True, required=False)
    ano_pub = serializers.IntegerField(required=False)

    class Meta:
        model = Livro
        fields = ['id', 'titulo', 'resumo', 'ano_pub', 'autores', 'data_pub']

    def validate(self, attrs):
        # Se não veio ano_pub mas veio data_pub
        if 'ano_pub' not in attrs and 'data_pub' in attrs:
            attrs['ano_pub'] = attrs['data_pub'].year

        return attrs

    def create(self, validated_data):
        validated_data.pop('data_pub', None)
        return super().create(validated_data)