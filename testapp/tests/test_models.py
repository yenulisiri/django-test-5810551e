from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_creation(self):
        """Test creating a Calculation model instance."""
        calculation = Calculation.objects.create(
            first_number=10.5,
            second_number=5.2,
            operation='add',
            result=15.7  # Pre-calculated for testing
        )
        self.assertEqual(calculation.first_number, 10.5)
        self.assertEqual(calculation.second_number, 5.2)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.7)
        self.assertIsNotNone(calculation.timestamp)

    def test_calculation_str_representation(self):
        """Test the __str__ method of the Calculation model."""
        calculation = Calculation.objects.create(
            first_number=10.5,
            second_number=5.2,
            operation='add',
            result=15.7
        )
        expected_string = "10.5 add 5.2 = 15.7"
        self.assertEqual(str(calculation), expected_string)

    def test_calculation_validation_division_by_zero(self):
        """Test model validation to prevent division by zero."""
        with self.assertRaises(ValidationError) as context:
            calculation = Calculation(
                first_number=10.0,
                second_number=0.0,
                operation='divide',
                result=0.0  # Dummy value
            )
            calculation.clean()  # Trigger the clean method
        self.assertEqual(str(context.exception), "['Division by zero is not allowed.']")

    def test_valid_calculation_no_error(self):
        """Test that a valid calculation does not raise a validation error."""
        calculation = Calculation(
            first_number=10.0,
            second_number=2.0,
            operation='divide',
            result=5.0
        )
        try:
            calculation.clean()
        except ValidationError:
            self.fail("ValidationError raised for a valid calculation.")