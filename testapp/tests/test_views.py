from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)  # Authenticate the client

    def test_calculation_list_get(self):
        """Test GET request to calculation list endpoint."""
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_calculation_create_post_add_positive(self):
        """Test POST request to create a new calculation (addition, positive floats)."""
        url = reverse('calculation-list')
        data = {
            'first_number': 10.5,
            'second_number': 5.2,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['first_number'], 10.5)
        self.assertEqual(response.data['second_number'], 5.2)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], 15.7)

    def test_calculation_create_post_add_negative(self):
        """Test POST request to create a new calculation (addition, positive and negative floats)."""
        url = reverse('calculation-list')
        data = {
            'first_number': 7.8,
            'second_number': -3.1,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['first_number'], 7.8)
        self.assertEqual(response.data['second_number'], -3.1)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], 4.7)

    def test_calculation_create_post_invalid_input(self):
        """Test POST request with invalid input (non-numeric)."""
        url = reverse('calculation-list')
        data = {
            'first_number': 'abc',
            'second_number': 2.5,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('first_number', response.data)  # Check for error message

    def test_calculation_create_post_overflow(self):
        """Test POST request with overflow condition."""
        url = reverse('calculation-list')
        data = {
            'first_number': 1.7976931348623157e+308,
            'second_number': 1.0e+308,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST) # or status.HTTP_500_INTERNAL_SERVER_ERROR, depending on the implementation
        self.assertIn('non_field_errors', response.data) # Check for error message

    def test_calculation_create_post_subtract_positive(self):
        """Test POST request to create a new calculation (subtraction, positive floats)."""
        url = reverse('calculation-list')
        data = {
            'first_number': 10.5,
            'second_number': 5.2,
            'operation': 'subtract'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['first_number'], 10.5)
        self.assertEqual(response.data['second_number'], 5.2)
        self.assertEqual(response.data['operation'], 'subtract')
        self.assertEqual(response.data['result'], 5.3)

    def test_calculation_create_post_subtract_negative(self):
        """Test POST request to create a new calculation (subtraction, negative floats)."""
        url = reverse('calculation-list')
        data = {
            'first_number': -5.0,
            'second_number': -2.5,
            'operation': 'subtract'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['first_number'], -5.0)
        self.assertEqual(response.data['second_number'], -2.5)
        self.assertEqual(response.data['operation'], 'subtract')
        self.assertEqual(response.data['result'], -2.5)

    def test_calculation_create_post_subtract_invalid_input(self):
        """Test POST request with invalid input (non-numeric) for subtraction."""
        url = reverse('calculation-list')
        data = {
            'first_number': 'abc',
            'second_number': 5.0,
            'operation': 'subtract'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('first_number', response.data)  # Check for error message

    def test_calculation_create_post_subtract_overflow(self):
        """Test POST request with overflow condition during subtraction."""
        url = reverse('calculation-list')
        data = {
            'first_number': 1.7976931348623157e+308,
            'second_number': -1.7976931348623157e+308,
            'operation': 'subtract'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST) # or status.HTTP_500_INTERNAL_SERVER_ERROR, depending on the implementation
        self.assertIn('non_field_errors', response.data) # Check for error message

    def test_calculation_create_post_multiply_positive(self):
        """Test POST request to create a new calculation (multiplication, positive floats)."""
        url = reverse('calculation-list')
        data = {
            'first_number': 2.5,
            'second_number': 4.0,
            'operation': 'multiply'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['first_number'], 2.5)
        self.assertEqual(response.data['second_number'], 4.0)
        self.assertEqual(response.data['operation'], 'multiply')
        self.assertEqual(response.data['result'], 10.0)

    def test_calculation_create_post_multiply_negative(self):
        """Test POST request to create a new calculation (multiplication, positive and negative floats)."""
        url = reverse('calculation-list')
        data = {
            'first_number': 2.5,
            'second_number': -4.0,
            'operation': 'multiply'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['first_number'], 2.5)
        self.assertEqual(response.data['second_number'], -4.0)
        self.assertEqual(response.data['operation'], 'multiply')
        self.assertEqual(response.data['result'], -10.0)

    def test_calculation_create_post_multiply_invalid_input(self):
        """Test POST request with invalid input (non-numeric) for multiplication."""
        url = reverse('calculation-list')
        data = {
            'first_number': 'abc',
            'second_number': 4.0,
            'operation': 'multiply'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('first_number', response.data)  # Check for error message

    def test_calculation_create_post_multiply_null_input(self):
        """Test POST request with null input for multiplication."""
        url = reverse('calculation-list')
        data = {
            'first_number': 2.5,
            'second_number': None,
            'operation': 'multiply'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('second_number', response.data)

    def test_calculation_create_post_divide_positive(self):
        """Test POST request to create a new calculation (division, positive floats)."""
        url = reverse('calculation-list')
        data = {
            'first_number': 10.0,
            'second_number': 2.0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['first_number'], 10.0)
        self.assertEqual(response.data['second_number'], 2.0)
        self.assertEqual(response.data['operation'], 'divide')
        self.assertEqual(response.data['result'], 5.0)

    def test_calculation_create_post_divide_negative(self):
        """Test POST request to create a new calculation (division, negative floats)."""
        url = reverse('calculation-list')
        data = {
            'first_number': -10.0,
            'second_number': 2.0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['first_number'], -10.0)
        self.assertEqual(response.data['second_number'], 2.0)
        self.assertEqual(response.data['operation'], 'divide')
        self.assertEqual(response.data['result'], -5.0)

    def test_calculation_create_post_divide_by_zero(self):
        """Test POST request to create a new calculation (division by zero)."""
        url = reverse('calculation-list')
        data = {
            'first_number': 10.0,
            'second_number': 0.0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)
        self.assertIn("Division by zero is not allowed.", response.data['non_field_errors'])

    def test_calculation_create_post_divide_invalid_input(self):
        """Test POST request with invalid input (non-numeric) for division."""
        url = reverse('calculation-list')
        data = {
            'first_number': 'abc',
            'second_number': 2.0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('first_number', response.data)  # Check for error message

    def test_calculation_detail_get(self):
        """Test GET request to calculation detail endpoint."""
        calculation = Calculation.objects.create(
            first_number=10.0,
            second_number=2.0,
            operation='divide',
            result=5.0
        )
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['first_number'], 10.0)
        self.assertEqual(response.data['second_number'], 2.0)
        self.assertEqual(response.data['operation'], 'divide')
        self.assertEqual(response.data['result'], 5.0)

    def test_calculation_detail_get_not_found(self):
        """Test GET request to calculation detail endpoint with invalid pk."""
        url = reverse('calculation-detail', kwargs={'pk': 999})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_calculation_detail_put(self):
        """Test PUT request to update a calculation."""
        calculation = Calculation.objects.create(
            first_number=10.0,
            second_number=2.0,
            operation='divide',
            result=5.0
        )
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {
            'first_number': 20.0,
            'second_number': 4.0,
            'operation': 'divide'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['first_number'], 20.0)
        self.assertEqual(response.data['second_number'], 4.0)
        self.assertEqual(response.data['operation'], 'divide')
        self.assertEqual(response.data['result'], 5.0) # result will be recalculated

    def test_calculation_detail_delete(self):
        """Test DELETE request to delete a calculation."""
        calculation = Calculation.objects.create(
            first_number=10.0,
            second_number=2.0,
            operation='divide',
            result=5.0
        )
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Calculation.objects.filter(pk=calculation.pk).exists())