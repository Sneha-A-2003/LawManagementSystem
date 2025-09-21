from django import forms
from lawfirm.models import enquiry, Appointment,Advocate

class AdvocateForm(forms.ModelForm):
    class Meta:
        model=Advocate
        fields='__all__'

class enquiryForm(forms.ModelForm):
    class Meta:
        model=enquiry
        fields="__all__"

class Appointment_form(forms.ModelForm):
    fee=forms.IntegerField(initial=500,disabled=True)
    class Meta:
        model=Appointment 
        # fields="__all__"
        fields=[
            'name','email','phone','address','advocate','case_type','description','case_doc','no_of_hearings','court_name','fee','booked_on',
        ] 