from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import StudentForm, CourseSchedForm, EnrollmentAppForm, StudentOrgsForm, ParentInfoForm
from .models import StudentInfo, CourseSchedule, EnrollmentApplication, StudentOrganizations, ParentGuardianInformation

# ----------------- LOGIN / REGISTER / LOGOUT -----------------
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('studentform')  # Redirect to students page after login
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        password2 = request.POST['password2']
        if password != password2:
            messages.error(request, "Passwords do not match")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
        else:
            user = User.objects.create_user(username=username, password=password)
            user.save()
            messages.success(request, "Account created successfully")
            return redirect('login')
    return render(request, 'register.html')


# ----------------- EXISTING APP VIEWS -----------------
def studentform(request):
    if not request.user.is_authenticated:  # Protect page
        return redirect('login')

    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('studentform')
    else:
        form = StudentForm()

    studentform = StudentInfo.objects.all()
    return render(request, 'StudentInfo.html', {'form': form, 'studentform': studentform})


def courseschedule(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = CourseSchedForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('courseschedule')
    else:
        form = CourseSchedForm()

    courseschedule = CourseSchedule.objects.all()
    return render(request, 'CourseSched.html', {'form': form, 'courseschedule': courseschedule})


def enrollmentapp(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = EnrollmentAppForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('enrollmentapp')
    else:
        form = EnrollmentAppForm()

    enrollmentapp = EnrollmentApplication.objects.all()
    return render(request, 'EnrollApp.html', {'form': form, 'enrollmentapp': enrollmentapp})


def studentorgs(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = StudentOrgsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('studentorgs')
    else:
        form = StudentOrgsForm()

    studentorgs = StudentOrganizations.objects.all()
    return render(request, 'StudentOrgs.html', {'form': form, 'studentorgs': studentorgs})


def parentinfoform(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = ParentInfoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('parentinfoform')
    else:
        form = ParentInfoForm()

    parentinfoform = ParentGuardianInformation.objects.all()
    return render(request, 'ParentInfo.html', {'form': form, 'parentinfoform': parentinfoform})
