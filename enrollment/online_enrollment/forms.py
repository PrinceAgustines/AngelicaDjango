from django import forms
from. models import StudentInfo, CourseSchedule, EnrollmentApplication, StudentOrganizations, ParentGuardianInformation

class StudentForm(forms.ModelForm):
  class Meta:
    model = StudentInfo
    fields = ['name', 'student_id', 'course', 'email', 'phone_no']

class CourseSchedForm(forms.ModelForm):
  class Meta:
    model = CourseSchedule
    fields = ['student_id', 'course_id', 'time', 'day', 'room']

class EnrollmentAppForm(forms.ModelForm):
    class Meta:
        model = EnrollmentApplication
        fields = ['student_id', 'student_name', 'course_applied_for', 'course_status', 'application_date']
        widgets = {
            'application_date': forms.DateInput(
                format='%d-%m-%y',  # Format: 08-11-25
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g., 08-11-25',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add the input format for the date field
        self.fields['application_date'].input_formats = ['%d-%m-%y']  # Accepts 08-11-25
        
class StudentOrgsForm(forms.ModelForm):
  class Meta:
    model = StudentOrganizations
    fields = ['organization_id', 'organization_name', 'description', 'adviser', 'membership']

class ParentInfoForm(forms.ModelForm):
  class Meta:
    model = ParentGuardianInformation
    fields = ['parents_name', 'contact_info', 'parents_birthdate', 'student_id', 'relationship_to_student']

