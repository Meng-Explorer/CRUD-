from django.db import models
from datetime import date
# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=100, default="New Blog")
    author_name = models.CharField(max_length=100, default="Admin")
    start_date = models.DateField(default=date.today)
    end_date = models.DateField(default=date.today)

    def __str__(self):
        return self.title
    
    
    
    
    
    
    
      