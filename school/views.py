
# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from .models import Student, Course, Enrollment
from .forms import StudentForm, CourseForm, StudentEnrollForm

# ---------- Students ----------
def student_list(request):
    students = Student.objects.all().order_by('name')
    return render(request, 'school/students/student_list.html', {'students': students})

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'school/students/student_detail.html', {'student': student})

def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'school/students/student_form.html', {'form': form, 'mode': 'Create'})

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_detail', pk=student.pk)
    else:
        form = StudentForm(instance=student)
    return render(request, 'school/students/student_form.html', {'form': form, 'mode': 'Edit'})

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'school/students/student_confirm_delete.html', {'student': student})


def manage_enrollment(request,pk):
    student = get_object_or_404(Student, id=pk)

    # Get courses student is enrolled in
    enrolled_courses = Course.objects.filter(enrollments__student=student)

    if request.method == "POST":
        form = StudentEnrollForm(request.POST)
        if form.is_valid():
            selected_courses = form.cleaned_data["courses"]

            # Remove enrollments not in selected_courses
            Enrollment.objects.filter(student=student).exclude(course__in=selected_courses).delete()

            # Add new enrollments (avoid duplicates)
            for course in selected_courses:
                Enrollment.objects.get_or_create(student=student, course=course)

            return redirect("student_detail", student_id=student.id)
    else:
        form = StudentEnrollForm(initial={"courses": enrolled_courses})

    return render(request, "school/manage_enrollment.html", {
        "student": student,
        "form": form,
        "enrolled_courses": enrolled_courses,
    })


# Quick add/remove (optional helpers)
def enroll_student_in_course(request, student_pk, course_pk):
    student = get_object_or_404(Student, pk=student_pk)
    course = get_object_or_404(Course, pk=course_pk)
    Enrollment.objects.get_or_create(student=student, course=course)
    return redirect('student_detail', pk=student.pk)

def unenroll_student_from_course(request, student_pk, course_pk):
    student = get_object_or_404(Student, pk=student_pk)
    course = get_object_or_404(Course, pk=course_pk)
    Enrollment.objects.filter(student=student, course=course).delete()
    return redirect('student_detail', pk=student.pk)

# ---------- Courses ----------
def course_list(request):
    courses = Course.objects.all()
    return render(request, "school/courses/course_list.html", {"courses": courses})

def course_detail(request, pk):
    course = get_object_or_404(Course, id=pk)
    enrollments = course.enrollments.select_related('student')  # all students enrolled
    return render(request, "school/courses/course_detail.html", {
        "course": course,
        "enrollments": enrollments
    })
    
def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'school/courses/course_form.html', {'form': form, 'mode': 'Create'})

def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect('course_detail', pk=course.pk)
    else:
        form = CourseForm(instance=course)
    return render(request, 'school/courses/course_form.html', {'form': form, 'mode': 'Edit'})

def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        course.delete()
        return redirect('course_list')
    return render(request, 'school/courses/course_confirm_delete.html', {'course': course})

# ---------- Reports ----------
def reports_overview(request):
    # Annotate each course with number of enrolled students
    courses = Course.objects.annotate(num_students=Count('enrollments'))

    # Optional: get all students
    students = Student.objects.all()

    # Example: students per course if needed
    course_students_map = {
        course.id: Student.objects.filter(enrollments__course=course)
        for course in courses
    }

    return render(request, "school/Reports/overview.html", {
        "courses": courses,
        "students": students,
        "course_students_map": course_students_map,
    })
