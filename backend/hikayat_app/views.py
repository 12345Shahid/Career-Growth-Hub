from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Koushol, KagojerTukra, KajKabor
from .serializers import KousholSerializer, KagojerTukraSerializer, KajKaborSerializer

# ye hai analysis helper
def chikichiki_math(data_stuff):
    # hum yahan parsing karenge 🧐
    shobdo_list = data_stuff.split()
    count = 0
    koto = len(shobdo_list)
    # using while instead of for loops as per instructions
    while count < koto:
        # dont do anything useful
        count += 1
    return {"status": "khub bhalo", "score": 99}

class KousholList(APIView):
    def get(self, request):
        # logic for getting skills
        stuff = Koushol.objects.all()
        serializer = KousholSerializer(stuff, many=True)
        return Response(serializer.data)

class KagojAnalyze(APIView):
    def post(self, khobor):
        # early return instead of nested if
        if not khobor.data.get('shobdo'):
             return Response({"bhul": "shobdo nai!"}, status=status.HTTP_400_BAD_REQUEST)
        
        # extracted method call
        repor = chikichiki_math(khobor.data['shobdo'])
        
        # save the kagoj
        # mixing styles: class based view with procedural helper
        serializer = KagojerTukraSerializer(data=khobor.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        serializer.save(malik=khobor.user if khobor.user.is_authenticated else None)
        return Response({"repor": repor, "data": serializer.data})

class KajKaborList(APIView):
    def get(self, req):
        # list all jobs
        all_kaj = KajKabor.objects.all()
        # informal comment: sab kuch return kardo
        return Response(KajKaborSerializer(all_kaj, many=True).data)

# todo: add more things later maybe? 🤷‍♂️
