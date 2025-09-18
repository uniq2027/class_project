from django.contrib import admin

# Register your models here.
#default admin page

from .models import StudentRegistration

admin.site.register(StudentRegistration)



from .models import  Register
admin.site.register(Register)




from .models import Author, Book


admin.site.register(Author)

admin.site.register(Book)


# from .models import Course,Student

# admin.site.register(Course)

# admin.site.register(Student)

from .models import Student, Course

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    filter_horizontal = ("courses",)   # Nice UI in admin

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("id", "title")