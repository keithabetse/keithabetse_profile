from django.contrib import admin
from .models import Profile, Skill, Experience, ExperiencePoint, Education, Project, ContactMessage


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 3


class ExperiencePointInline(admin.TabularInline):
    model = ExperiencePoint
    extra = 2


class ExperienceInline(admin.StackedInline):
    model = Experience
    extra = 1
    show_change_link = True


class EducationInline(admin.TabularInline):
    model = Education
    extra = 1


class ProjectInline(admin.StackedInline):
    model = Project
    extra = 1


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    inlines = [SkillInline, ExperienceInline, EducationInline, ProjectInline]
    list_display = ['full_name', 'title', 'email', 'location']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    inlines = [ExperiencePointInline]
    list_display = ['role', 'company', 'start_date', 'end_date']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'sent_at', 'is_read']
    list_filter = ['is_read']
    readonly_fields = ['name', 'email', 'subject', 'message', 'sent_at']

    def mark_read(self, request, queryset):
        queryset.update(is_read=True)
    mark_read.short_description = "Mark selected as read"
    actions = [mark_read]


admin.site.register(Skill)
admin.site.register(Education)
admin.site.register(Project)
