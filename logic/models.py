from django.db import models
import numpy as np
import json
# Create your models here.

class UploadedFile(models.Model):
    file = models.FileField(upload_to='uploads/')
    uploaded_by= models.CharField(max_length=30,default="")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    numeric_array = models.JSONField(default=list)
    prediction=models.CharField(max_length=30,default="")

    def set_numpy_array(self, np_array):
        """Convert numpy array to list and store"""
        self.numeric_array = np_array.tolist()
    
    def get_numpy_array(self):
        """Convert stored list back to numpy array"""
        return np.array(self.numeric_array)
