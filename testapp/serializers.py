from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    """
    Serializer for the Calculation model.
    """
    class Meta:
        model = Calculation
        fields = '__all__'
        read_only_fields = ['result', 'timestamp']

    def validate(self, data):
        """
        Additional validation to prevent division by zero at the serializer level.
        """
        if data['operation'] == 'divide' and data['second_number'] == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")
        return data

    def create(self, validated_data):
        """
        Performs the calculation and saves the result.
        """
        first_number = validated_data['first_number']
        second_number = validated_data['second_number']
        operation = validated_data['operation']

        if operation == 'add':
            result = first_number + second_number
        elif operation == 'subtract':
            result = first_number - second_number
        elif operation == 'multiply':
            result = first_number * second_number
        elif operation == 'divide':
            result = first_number / second_number
        else:
            raise serializers.ValidationError("Invalid operation.")

        validated_data['result'] = result
        return Calculation.objects.create(**validated_data)