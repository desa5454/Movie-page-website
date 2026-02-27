from django.db import models

# Create your models here.

class Genre(models.Model):
    name=models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class Movie(models.Model):
    Title=models.CharField(max_length=200)
    description=models.TextField()
    year=models.IntegerField()
    genre=models.ForeignKey(Genre, on_delete=models.CASCADE)
    poster=models.ImageField(null=True, blank=True)

    def __str__(self):
        return self.Title
    
class Review(models.Model):
    movie=models.ForeignKey(Movie,on_delete=models.CASCADE)
    username=models.CharField(max_length=100)
    rating=models.IntegerField()
    comment=models.TextField()

    def __str__(self):
        return f" {self.username}-{self.movie.Title}"
