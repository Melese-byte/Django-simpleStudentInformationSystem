from django import forms
from .models import Student, Course, Enrollment


class BootstrapModelForm(forms.ModelForm):
    """Add Bootstrap classes to all fields automatically."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            base = "form-control"
            if isinstance(field.widget, (forms.Select, forms.SelectMultiple)):
                base = "form-select"
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs["class"] = "form-check-input"
            else:
                field.widget.attrs["class"] = field.widget.attrs.get("class", "") + " " + base
            field.widget.attrs["placeholder"] = field.label


class StudentForm(BootstrapModelForm):
    class Meta:
        model = Student
        fields = ["name", "email", "department", "gpa"]


class CourseForm(BootstrapModelForm):
    class Meta:
        model = Course
        fields = ["name", "code", "credit_hours"]


class EnrollmentForm(forms.ModelForm):
    """Form to enroll a student in a course."""
    class Meta:
        model = Enrollment
        fields = ["student", "course"]


class StudentEnrollForm(forms.Form):
    """Manage a student's enrollments with a multi-select of courses."""
    courses = forms.ModelMultipleChoiceField(
        queryset=Course.objects.all(),
        widget=forms.SelectMultiple(attrs={"class": "form-select", "size": 10}),
        required=False
    )
