from django.shortcuts import render, redirect
from lawfirm.models import Advocate,AlltypeCases,enquiry,Appointment
from lawfirm.forms import enquiryForm,Appointment_form,AdvocateForm
from django.contrib.auth.decorators import login_required
from lawfirm.utils import send_email_view

# Create your views here.
def law_home(request):
    sample= AlltypeCases.objects.all()[:4]
    return render(request, 'law_home.html',{'sample':sample})

def advocate_list(request):
    advocates = Advocate.objects.all()
    return render(request, 'advocate_list.html', {'advocates': advocates})

def all_cases(request):
    cases = AlltypeCases.objects.all()
    return render(request, 'allcases.html', {'cases': cases})

def enquiry(request):
    if request.method == 'POST':
        form = enquiryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return render(request, 'enquiry.html', {'form': enquiryForm(), 'success': True})
    else:
        form = enquiryForm()
    return render(request, 'enquiry.html', {'form': form})

@login_required
def appointment(request):
    if request.method == 'POST':
        form = Appointment_form(request.POST, request.FILES)
        if form.is_valid():
            # Save appointment to DB
            appointment = form.save(commit=False)
            appointment.user = request.user  # link to logged-in user
            appointment.save()

            # Send email notification
            email = form.cleaned_data['email']
            send_email_view(email)

            # Reset the form after saving
            form = Appointment_form()

    else:
        form = Appointment_form()

    # Fetch only the logged-in user's appointments
    user_appointments = Appointment.objects.filter(user=request.user).order_by('-booked_on')

    return render(request, 'appointment.html', {
        'form': form,
        'user_appointments': user_appointments
    })

