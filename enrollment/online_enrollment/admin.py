from django.contrib import admin
from .models import TestingDatabase, StudentInfo, CourseSchedule, EnrollmentApplication, StudentOrganizations, ParentGuardianInformation

admin.site.register(TestingDatabase)
admin.site.register(StudentInfo)
admin.site.register(CourseSchedule)
admin.site.register(EnrollmentApplication)
admin.site.register(StudentOrganizations)
admin.site.register(ParentGuardianInformation)
