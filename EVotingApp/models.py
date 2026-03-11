from django.db import models

# Create your models here.
# EVotingApp/models.py
from django.db import models

class Register(models.Model):
    username = models.CharField(max_length=255, primary_key=True)
    password = models.CharField(max_length=255)
    contact = models.CharField(max_length=50, blank=True, null=True)
    email = models.CharField(max_length=255, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    image = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.username

class AddParty(models.Model):
    candidatename = models.CharField(max_length=255, primary_key=True)
    partyname = models.CharField(max_length=255, blank=True, null=True)
    areaname = models.CharField(max_length=255, blank=True, null=True)
    image = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.candidatename
