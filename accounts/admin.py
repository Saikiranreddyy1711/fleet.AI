from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('email', 'username', 'role', 'organization', 'account_status', 'is_staff')
    list_filter = ('role', 'account_status', 'is_staff', 'is_superuser')
    search_fields = ('email', 'username', 'first_name', 'last_name', 'organization')
    
    fieldsets = UserAdmin.fieldsets + (
        ('Personal Info', {'fields': ('gender', 'date_of_birth', 'profile_image')}),
        ('Location', {'fields': ('country', 'state', 'city', 'address', 'zip_code')}),
        ('Professional Info', {'fields': ('role', 'department', 'organization', 'job_title')}),
        ('Status & Verification', {'fields': ('account_status', 'email_verified', 'phone_verified')}),
        ('Security & Auditing', {'fields': ('login_count', 'password_changed_date', 'failed_login_attempts', 'account_locked', 'two_factor_enabled')}),
        ('Preferences', {'fields': ('theme_preference', 'language', 'time_zone')}),
    )
