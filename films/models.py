from django.db import models

class Person(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birthdate = models.DateField(null=True, blank=True)

    def __str__(self):
        return (self.first_name + ' ' + self.last_name)

class Film(models.Model):
    title = models.CharField(max_length=200)
    studio = models.ForeignKey("Studio", on_delete=models.SET_NULL, null=True)
    actors = models.ManyToManyField(Person, related_name="actor_films", blank=True)
    directors = models.ManyToManyField(Person, related_name="director_films", blank=True)
    producers = models.ManyToManyField(Person, related_name="producer_films", blank=True)
    def __str__(self):
        return self.title
    
class Media(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name="media")
    file = models.FileField(upload_to="films/")
    media_type = models.CharField(max_length=50) 
    
class Studio(models.Model):
    name = models.CharField(max_length=200)
    def __str__(self):
        return self.name
    
class Review(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name="reviews")
    author = models.ForeignKey(Person, on_delete=models.CASCADE)
    text = models.TextField()