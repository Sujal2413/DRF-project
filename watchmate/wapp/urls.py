from django.urls import path
from wapp.views import hod_list, hod_details

urlpatterns = [
    path('list/', hod_list, name= 'HOD-list'),
    path('<int:pk>', hod_details, name= 'HOD-details')
]