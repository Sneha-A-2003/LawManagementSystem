from django.urls import path
from lawfirm import views



urlpatterns = [
    path('', views.law_home, name='lawfirm-home'),
    path('advocates/', views.advocate_list, name='lawfirm-advocates'),
    path('allcases/', views.all_cases, name='lawfirm-allcases'),
    path('enquiry/',views.enquiry,name='lawfirm-enquiry'),
    path('appointment/', views.appointment, name='lawfirm-appointment')
]
