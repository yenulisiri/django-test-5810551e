from django.db import models
from django.contrib.auth.models import User

class Calculation(models.Model):
    """
    Represents a single calculation. Stores the operands, operation, and result.
    """
    first_number = models.FloatField(help_text="First operand")
    second_number = models.FloatField(help_text="Second operand")
    operation = models.CharField(
        max_length=10,
        choices=[
            ('add', 'Addition'),
            ('subtract', 'Subtraction'),
            ('multiply', 'Multiplication'),
            ('divide', 'Division'),
        ],
        help_text="Type of operation performed"
    )
    result = models.FloatField(help_text="Result of the calculation")
    timestamp = models.DateTimeField(auto_now_add=True, help_text="Timestamp of the calculation")

    def __str__(self):
        return f"{self.first_number} {self.operation} {self.second_number} = {self.result}"

    def clean(self):
        """
        Validates the model fields before saving.  Specifically handles division by zero.
        """
        if self.operation == 'divide' and self.second_number == 0:
            raise models.ValidationError("Division by zero is not allowed.")