from django.db import models

class TestingDatabase(models.Model):
    test_field = models.CharField(max_length=100)

    def __str__(self):
        return self.test_field

class StudentInfo(models.Model):
  name = models.CharField(max_length=100) 
  student_id = models.CharField(max_length=100)
  course = models.CharField(max_length=100)
  email = models.EmailField()
  phone_no = models.CharField(max_length=15)

  def __str__(self):
    return f"{self.name}"
  
class CourseSchedule(models.Model):
  student_id = models.CharField(max_length=100)
  course_id = models.CharField(max_length=100)
  time = models.CharField(max_length=100)
  day = models.CharField(max_length=100)
  room = models.CharField(max_length=100)

  def __str__(self):
    return f"{self.student_id}"
  
class EnrollmentApplication(models.Model):
  student_id = models.CharField(max_length=100) 
  student_name = models.CharField(max_length=100)
  course_applied_for = models.CharField(max_length=100)
  course_status = models.CharField(max_length=100)
  application_date = models.DateField()

  def __str__(self):
    return f"{self.student_id}"
  
class StudentOrganizations(models.Model):
  organization_id = models.CharField(max_length=100) 
  organization_name = models.CharField(max_length=100)
  description = models.CharField(max_length=100)
  adviser = models.CharField(max_length=100)
  membership = models.IntegerField()

  def __str__(self):
    return f"{self.organization_id}"
  
class ParentGuardianInformation(models.Model):
  parents_name = models.CharField(max_length=100)
  contact_info = models.CharField(max_length=15)
  parents_birthdate = models.DateField()  
  student_id = models.CharField(max_length=100)
  relationship_to_student = models.CharField(max_length=100)

  def __str__(self):
    return f"{self.parents_name}"
