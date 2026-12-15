# Loyiha: DRF Custom Permissions (Mentor / Student Rollar API)
# Muallif: Eshamatov Bektursun Jasur o‘g‘li (1004-guruh, 10-sinf)
from django.db import models
from django.contrib.auth.models import User

class Assignment(models.Model):
    title = models.CharField(max_length=200)
    subject = models.CharField(max_length=100, default="Python")
    max_score = models.PositiveIntegerField(default=100)
    deadline = models.DateField(null=True, blank=True)
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="assignments_items")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Assignment #{self.pk}"
