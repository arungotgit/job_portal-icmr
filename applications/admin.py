from django.contrib import admin
from .models import Application, ApplicationBasic, ApplicationStep2, EducationQualification, Experience, Referee, Certificate
from import_export.admin import ExportMixin


class ApplicationBasicInline(ExportMixin, admin.StackedInline):
    model = ApplicationBasic
    extra = 0

class Step2Inline(ExportMixin, admin.StackedInline):
    model = ApplicationStep2
    extra = 0

class EducationInline(ExportMixin, admin.TabularInline):
    model = EducationQualification
    extra = 0

class ExperienceInline(ExportMixin, admin.TabularInline):
    model = Experience
    extra = 0

class RefereeInline(ExportMixin, admin.TabularInline):
    model = Referee
    extra = 0

class CertificateInline(ExportMixin, admin.TabularInline):
    model = Certificate
    extra = 0


@admin.register(Application)
class ApplicationAdmin(ExportMixin, admin.ModelAdmin):
    inlines = [
        ApplicationBasicInline,
        Step2Inline,
        EducationInline,
        ExperienceInline,
        RefereeInline,
        CertificateInline
    ]