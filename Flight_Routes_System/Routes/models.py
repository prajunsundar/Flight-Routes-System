from django.db import models

class AirportRoute(models.Model):
    POSITION_CHOICES=[('Right','Right'),
                      ('Left','Left')]
    airport_code=models.CharField(max_length=20)
    position=models.CharField(max_length=20,choices=POSITION_CHOICES)
    duration=models.FloatField()

    def __str__(self):
        return self.airport_code



