from django.core.validators import RegexValidator
from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    department = models.CharField(
        max_length=50,
        choices=[
            ("Sales", "Sales"),
            ("HR", "HR"),
            ("IT","IT"),
            ("Finance","Finance"),
            ("Operations","Operations"),
        ]
    )
    phone_regex = RegexValidator(
        regex=r'^[6-9]\d{9}$',
        message="Phone number must be 10 digits and start with 6-9."
    )

    phoneno = models.CharField(validators=[phone_regex], max_length=10, unique=True)

    def __str__(self):
        return self.name

