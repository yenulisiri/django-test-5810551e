from django.test import TestCase
from rest_framework.exceptions import ValidationError
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def test_calculation_serializer_valid_data(self):
        """Test serializer with valid data."""
        data = {
            'first_number': 10.5,
            'second_number': 5.2,
            'operation': 'add',
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.first_number, 10.5)
        self.assertEqual(calculation.second_number, 5.2)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.7)  # Correct sum

    def test_calculation_serializer_invalid_data(self):
        """Test serializer with invalid data (division by zero)."""
        data = {
            'first_number': 10.0,
            'second_number': 0.0,
            'operation': 'divide',
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("Division by zero is not allowed.", serializer.errors['non_field_errors'])

    def test_calculation_serializer_invalid_data_non_numeric(self):
        """Test serializer with invalid data (non-numeric input)."""
        data = {
            'first_number': 'abc',
            'second_number': 5.0,
            'operation': 'add',
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("A valid number is required.", serializer.errors['first_number'])

    def test_calculation_serializer_create_add(self):
        """Test serializer create method with addition."""
        data = {
            'first_number': 5.0,
            'second_number': 3.0,
            'operation': 'add',
        }
        serializer = CalculationSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        calculation = serializer.create(validated_data=serializer.validated_data)
        self.assertEqual(calculation.result, 8.0)

    def test_calculation_serializer_create_subtract(self):
        """Test serializer create method with subtraction."""
        data = {
            'first_number': 10.0,
            'second_number': 5.0,
            'operation': 'subtract',
        }
        serializer = CalculationSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        calculation = serializer.create(validated_data=serializer.validated_data)
        self.assertEqual(calculation.result, 5.0)

    def test_calculation_serializer_create_multiply(self):
        """Test serializer create method with multiplication."""
        data = {
            'first_number': 6.0,
            'second_number': 7.0,
            'operation': 'multiply',
        }
        serializer = CalculationSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        calculation = serializer.create(validated_data=serializer.validated_data)
        self.assertEqual(calculation.result, 42.0)

    def test_calculation_serializer_create_divide(self):
        """Test serializer create method with division."""
        data = {
            'first_number': 10.0,
            'second_number': 2.0,
            'operation': 'divide',
        }
        serializer = CalculationSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        calculation = serializer.create(validated_data=serializer.validated_data)
        self.assertEqual(calculation.result, 5.0)

    def test_calculation_serializer_create_invalid_operation(self):
        """Test serializer create method with invalid operation."""
        data = {
            'first_number': 10.0,
            'second_number': 2.0,
            'operation': 'invalid',
        }
        serializer = CalculationSerializer(data=data)
        with self.assertRaises(ValidationError) as context:
            serializer.is_valid(raise_exception=True)
            serializer.create(validated_data=serializer.validated_data)
        self.assertEqual(str(context.exception.detail['non_field_errors'][0]), 'Invalid operation.')

    def test_calculation_serializer_read_only_fields(self):
        """Test that 'result' and 'timestamp' fields are read-only."""
        serializer = CalculationSerializer()
        self.assertEqual(serializer.fields['result'].read_only, True)
        self.assertEqual(serializer.fields['timestamp'].read_only, True)