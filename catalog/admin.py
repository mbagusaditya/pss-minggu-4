from django.contrib import admin

from users.models import User

from .models import Assignment, Course, Enrollment, Lesson, Submission

# admin.site.register(Assignment)
admin.site.register(Submission)
admin.site.register(User)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "lecturer", "is_active")
    search_fields = ("code", "title")
    list_filter = ("is_active",)


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("course", "title", "order")
    search_fields = ("title", "course__title")
    list_filter = ("course",)


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "enrolled_at")
    search_fields = ("student__username", "course__title")
    list_filter = ("course",)


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    # Di dalam class AssignmentAdmin yang sudah terdaftar:
    list_display = ("id", "course", "title", "deadline")
    search_fields = ("title", "course__code")
    list_filter = ("course",)
