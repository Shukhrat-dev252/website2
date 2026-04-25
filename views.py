from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def index(request):
    # Логика поиска и вывода списка студентов
    query = request.GET.get('search')

    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        if name and age:
            Student.objects.create(name=name, age=age)
        return redirect('home')

    if query:
        students_list = Student.objects.filter(name__icontains=query).order_by('-id')
    else:
        students_list = Student.objects.all().order_by('-id')

    return render(request, 'about/index.html', {'students': students_list})

def about(request):
    # Страница "Myself"
    return render(request, 'about/about.html')

def info(request):
    # Страница подробной информации (после нажатия красной кнопки)
    return render(request, 'about/info.html')

# НОВАЯ ФУНКЦИЯ ДЛЯ КОНТАКТОВ
def contact(request):
    # Страница с номером телефона
    return render(request, 'about/contact.html')

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('home')

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.name = request.POST.get("name")
        student.age = request.POST.get("age")
        student.save()
        return redirect('home')
    return render(request, 'about/edit.html', {'student': student})