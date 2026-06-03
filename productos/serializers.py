from rest_framework import serializers
from .models import Producto

class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Producto
        fields = '__all__'

    sku = serializers.CharField(
        error_messages={
            "unique": "El SKU ya está registrado."
        }
    )

    stock = serializers.IntegerField(
        min_value=0,
        error_messages={
            'min_value': 'El stock no puede ser negativo.'
        }
    )

    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError(
                "El nombre debe tener al menos 3 caracteres."
            )
        return value

    def validate_descripcion(self, value):
        palabras_prohibidas = ["malo", "ilegal", "prohibido"]

        for palabra in palabras_prohibidas:
            if palabra.lower() in value.lower():
                raise serializers.ValidationError(
                    f"La descripción contiene una palabra prohibida: {palabra}"
                )

        return value

    # Validaciones dell negocio
    def validate(self, data):

        if data["precio"] <= 0:
            raise serializers.ValidationError({
                "precio": "El precio debe ser mayor que 0."
            })

        stock = serializers.IntegerField(
        min_value=0,
        error_messages={
            'min_value': 'El stock no puede ser negativo.'
        }
    )

        existe = Producto.objects.filter(
            nombre=data["nombre"],
            categoria=data["categoria"]
        )

        if self.instance:
            existe = existe.exclude(id=self.instance.id)

        if existe.exists():
            raise serializers.ValidationError({
                "nombre": "Ya existe un producto con ese nombre en esta categoría."
            })

        return data