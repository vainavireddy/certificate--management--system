from django.contrib import admin
from .models import Student, Course, Certificate

# Register your models here.

admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Certificate)
