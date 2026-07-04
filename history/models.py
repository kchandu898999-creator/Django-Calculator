from django.db import models
from django.contrib.auth.models import User


class CalculationHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='calculations')
    calculator_name = models.CharField(max_length=100, default='Basic')
    expression = models.CharField(max_length=255)
    result = models.CharField(max_length=255)
    is_favorite = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=['user', '-created_at']),
            models.Index(fields=['user', 'is_favorite']),
        ]

    def __str__(self):
        return f"[{self.calculator_name}] {self.expression} = {self.result}"