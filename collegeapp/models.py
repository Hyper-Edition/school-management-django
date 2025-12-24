from django.db import models

class student(models.Model):
    st_name = models.CharField(max_length=50)
    st_add = models.CharField(max_length=100)
    st_pho = models.CharField(max_length=15)  
    st_age = models.IntegerField()
    st_gal = models.EmailField()  
    st_cou = models.CharField(max_length=50)
    st_photo = models.ImageField(upload_to='image/')  
