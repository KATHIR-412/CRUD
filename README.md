# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date:
## AIM15/10/2026

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM
    <!DOCTYPE html>
    <html>
    <head><title>Student Form</title></head>
    <body>
        <h2>{% if student %}Update{% else %}Add{% endif %} Student</h2>
        <form method="POST">
            {% csrf_token %}
            Name: <input type="text" name="name" value="{{ student.name|default:'' }}" required><br><br>
            Roll No: <input type="text" name="roll_no" value="{{ student.roll_no|default:'' }}" required><br><br>
            Department: <input type="text" name="department" value="{{ student.department|default:'' }}" required><br><br>
            Email: <input type="email" name="email" value="{{ student.email|default:'' }}" required><br><br>
            <button type="submit">Save</button>
        </form>
        <br><a href="{% url 'student_list' %}">Back to List</a>
    </body>
    </html>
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
    from django.urls import path
    from . import views

    urlpatterns = [
        path('', views.student_list, name='student_list'),
        path('add/', views.add_student, name='add_student'),
        path('update/<int:id>/', views.update_student, name='update_student'),
        path('delete/<int:id>/', views.delete_student, name='delete_student'),
    ]


## OUTPUT
<img width="1227" height="515" alt="Screenshot 2026-12-09 185047" src="https://github.com/user-attachments/assets/bb50d224-33ed-4dd9-80fc-213a9cc3f2bb" />



## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.


