from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# READ
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})

# CREATE
def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            roll_no=request.POST['roll_no'],
            department=request.POST['department'],
            email=request.POST['email']
        )
        return redirect('student_list')
    return render(request, 'student_form.html')

# UPDATE
def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.roll_no = request.POST['roll_no']
        student.department = request.POST['department']
        student.email = request.POST['email']
        student.save()
        return redirect('student_list')
    return render(request, 'student_form.html', {'student': student})

# DELETE
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')