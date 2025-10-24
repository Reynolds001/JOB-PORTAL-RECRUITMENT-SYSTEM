from django.db import models

# Create your models here.

class job (models.Model):
    tittle=models.CharField(max_length=100)
    department=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    salary = models.PositiveIntegerField()

def __str___(self):
    return f"{self.tittle} ({self.location})"

class application(models.Model):
 name = models.CharField(max_length= 100)
 email=models.EmailField()
 resume=models.TextField()
 position = models.ForeignKey(job, on_delete=models.CASCADE) # rudiaaa
 resume_score=models.IntegerField()
 location_points=models.IntegerField()
 final_score=models.IntegerField()

class Meta:
 unique_together = ('email', 'position')

def __str__  (self):
 return f"{self.name}- {self.position.tittle} , {self.final_score}"  # jina - kazi, final_score

