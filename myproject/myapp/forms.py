from django import forms

class ContactForm(forms.Form):
    name=forms.CharField(label="name",max_length=100)
    email=forms.EmailField(label='email')
    message=forms.CharField(widget=forms.Textarea,label='message')





# charefield   textinput        textarea,passwordinput
# emailfield   emailinput       textinput,textarea
#                               radioselect
#                               choicefield

from .models import StudentRegistration

class Registration(forms.ModelForm):
    class Meta:
        model=StudentRegistration
        fields="__all__"
 
    




# class JobApplicationForm(forms.Form):
#     POSITION_CHOICES = [
#         ("DEV", "Developer"),
#         ("TST", "Tester"),
#         ("DSN", "Designer"),
#     ]

#     full_name = forms.CharField(max_length=100)
#     email = forms.EmailField()
#     position = forms.ChoiceField(choices=POSITION_CHOICES)
#     resume = forms.FileField()

    # def clean_email(self):
    #     email = self.cleaned_data.get("email")
    #     from .models import JobApplication  
    #     if JobApplication.objects.filter(email=email).exists():
    #         raise forms.ValidationError("This email is already registered!")
    #     return email

from .models import JobApplication

class JobApplicationForm(forms.ModelForm):
    class Meta:
        model=JobApplication
        fields="__all__"
 



# 5. *Appointment Booking System*

#    * Fields: patient_name, doctor_name, date, time.
#    * Prevent booking same doctor at same time (custom validation).




from .models import Appointment

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = "__all__"



    def clean(self):
        cleaned_data = super().clean()
        doctor = cleaned_data.get("doctor_name")
        date = cleaned_data.get("date")
        time = cleaned_data.get("time")

        if doctor and date and time:
            if Appointment.objects.filter(doctor_name=doctor, date=date, time=time).exists():
                raise forms.ValidationError("This doctor already has an appointment at that time!")
        return cleaned_data
