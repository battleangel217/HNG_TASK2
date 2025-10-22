from django.db import models

# Create your models here.

class PropertiesModel(models.Model):
    length = models.PositiveIntegerField()
    is_palindrome = models.BooleanField()
    unique_characters = models.IntegerField()
    word_count = models.IntegerField()
    sha256_hash = models.TextField()
    character_frequency_map = models.JSONField()



class ValueModel(models.Model):
    id = models.CharField(max_length=100, unique=True)
    value = models.CharField(max_length=200, unique=True, primary_key=True)
    properties = models.OneToOneField(PropertiesModel, on_delete=models.CASCADE, related_name="properties")
    created_at = models.DateTimeField(auto_now_add=True)
