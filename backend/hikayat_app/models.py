from django.db import models
from django.contrib.auth.models import User

# todo: fix this weird model later 🙄
class Koushol(models.Model):
    # naam of the skill
    naam = models.CharField(max_length=100)
    # is it important? maybe
    shotti = models.BooleanField(default=True)
    
    def __str__(self):
        return self.naam

class KagojerTukra(models.Model):
    # who owns this kagoj
    malik = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    # the text content
    shobdo = models.TextField()
    # what skills are here
    koushol_gulo = models.ManyToManyField(Koushol, blank=True)
    # when was it made
    kokhon = models.DateTimeField(auto_now_add=True)

    def chikichiki_report(self):
        # some weird method for experiment
        return f"Kagoj by {self.malik.username} at {self.kokhon}"

class KajKabor(models.Model):
    # what job is this
    titolo = models.CharField(max_length=200)
    # description
    bolbo_na = models.TextField()
    # needed skills
    dorkar_koushol = models.ManyToManyField(Koushol)
    # money?
    taka_poysha = models.IntegerField(default=0)

    def __str__(self):
        return self.titolo

# inconsistent spacing here...
    
    
class Bondhu(models.Model):
    # user profile
    insan = models.OneToOneField(User, on_delete=models.CASCADE)
    # bio or something
    kotha = models.TextField(blank=True)
    # profile pic?
    chobi_url = models.URLField(blank=True)
    
    def info_get(self):
        # blond comment: it returns user info but actually just string
        return "Bondhu info hobe ekhane"
