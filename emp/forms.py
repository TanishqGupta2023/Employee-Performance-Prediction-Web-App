from django import forms
from .models import Employee
from django import forms
class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name', 'department', 'email', 'phoneno']

    def clean_phoneno(self):
        phone = self.cleaned_data.get('phoneno')
        if not phone.startswith(('6', '7', '8', '9')):
            raise forms.ValidationError("Phone number must start with 6, 7, 8, or 9.")
        if len(phone) != 10:
            raise forms.ValidationError("Phone number must be exactly 10 digits.")
        return phone
    
class PredictionForm(forms.Form):
    age = forms.IntegerField()
    gender = forms.ChoiceField(choices=[('Male', 'Male'), ('Female', 'Female')])
    department = forms.ChoiceField(choices=[('Sales', 'Sales'), ('HR', 'HR'), ('IT', 'IT'), ('Finance', 'Finance'), ('Operations', 'Operations')])
    education_level = forms.ChoiceField(choices=[('High School', 'High School'), ('Bachelors', 'Bachelors'), ('Masters', 'Masters'), ('PhD', 'PhD')])
    years_at_company = forms.IntegerField()
    num_projects = forms.IntegerField()
    monthly_income = forms.IntegerField()
    training_hours = forms.IntegerField()
    absenteeism_days = forms.IntegerField()
    satisfaction_score = forms.FloatField()
