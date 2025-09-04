from django.db import models
from django.core.validators import RegexValidator
from django.utils import timezone

class Registro(models.Model):
    mci = models.CharField(
        max_length=9,
        validators=[RegexValidator(r'^\d{1,9}$', 'O MCI deve conter apenas números.')]
        )
    descricao = models.CharField(max_length=100)
    data = models.DateField(default=timezone.now)

    def __str__(self):
        return self.mci
