import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hub_core.settings')
django.setup()

from hikayat_app.models import Koushol, KajKabor, KagojerTukra
from django.contrib.auth.models import User

def populate():
    # bheed jama karo 😂
    s1, _ = Koushol.objects.get_or_create(naam='Python', shotti=True)
    s2, _ = Koushol.objects.get_or_create(naam='React', shotti=True)
    s3, _ = Koushol.objects.get_or_create(naam='Jadoo', shotti=False)
    
    k1, _ = KajKabor.objects.get_or_create(titolo='Software Engineer', bolbo_na='Bahut kaam hai bhai!')
    k1.dorkar_koushol.add(s1, s2)
    
    print("Populated data gulo done!")

if __name__ == "__main__":
    populate()
