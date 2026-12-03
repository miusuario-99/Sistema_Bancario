from rest_framework import serializers
from .models import Cliente


class ClienteSerializer(serializers.ModelSerializer):

    class Meta:
        model = Cliente
        fields = [
            'id',
            'dni',
            'nombres',
            'apellidos',
            'fecha_nacimiento',
            'direccion',
            'telefono',
            'correo',
            'estado',
            'fecha_registro',
        ]
        read_only_fields = ['id', 'fecha_registro']
