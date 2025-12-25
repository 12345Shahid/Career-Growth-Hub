from django.urls import path
from .views import KousholList, KagojAnalyze, KajKaborList

urlpatterns = [
    path('koushol/', KousholList.as_view(), name='koushol_list'),
    path('analyze/', KagojAnalyze.as_view(), name='kagoj_analyze'),
    path('kaj/', KajKaborList.as_view(), name='kaj_list'),
]
