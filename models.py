from django.db import models
from django.contrib.auth.models import User
from PIL import Image


# Extending User Model Using a One-To-One Link
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    avatar = models.ImageField(default='default.jpg', upload_to='profile_images')
    bio = models.TextField()

    def __str__(self):
        return self.user.username

    # resizing images
    def save(self, *args, **kwargs):
        super().save()

        img = Image.open(self.avatar.path)

        if img.height > 100 or img.width > 100:
            new_img = (100, 100)
            img.thumbnail(new_img)
            img.save(self.avatar.path)

class UserPredictModel(models.Model):
    Soil_pH = models.FloatField()
    Soil_Organic_Carbon = models.FloatField()
    Cation_Exchange_Capacity = models.FloatField()
    Electrical_Conductivity = models.FloatField()
    Soil_Bulk_Density = models.FloatField()
    Soil_Moisture_Content = models.FloatField()
    Biochar_Application_Rate = models.FloatField()

    # Dropdown inputs → give max_length
    Biochar_Feedstock_Type = models.CharField(max_length=100)
    Fertilizer_Name = models.CharField(max_length=100)

    Temperature = models.FloatField()
    Humidity = models.FloatField()

    # Output Field
    Soil_Health_Improvement = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self):
        return f"Soil Health: {self.Soil_Health_Improvement}"







class FatModel(models.Model):
    Soil_color = models.IntegerField()
    Nitrogen = models.FloatField()
    Phosphorus = models.FloatField()
    Potassium = models.FloatField()
    pH = models.FloatField()
    Rainfall = models.FloatField()
    Temperature = models.FloatField()
    Crop = models.IntegerField()
    actual_output=models.CharField(max_length=200)
    def __str__(self):
        return f"Prediction: {self.actual_output}"

          