import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMINISTRATOR = 'ADMIN', _('Administrator')
        FLEET_MANAGER = 'FLEET_MANAGER', _('Fleet Manager')
        DISPATCHER = 'DISPATCHER', _('Dispatcher')
        MAINTENANCE_ENGINEER = 'MAINTENANCE_ENGINEER', _('Maintenance Engineer')
        DRIVER = 'DRIVER', _('Driver')
        FUEL_ANALYST = 'FUEL_ANALYST', _('Fuel Analyst')
        DATA_ANALYST = 'DATA_ANALYST', _('Data Analyst')
        GUEST = 'GUEST', _('Guest User')
        SUPER_ADMIN = 'SUPER_ADMIN', _('Super Administrator')

    class Gender(models.TextChoices):
        MALE = 'M', _('Male')
        FEMALE = 'F', _('Female')
        OTHER = 'O', _('Other')
        PREFER_NOT_TO_SAY = 'P', _('Prefer not to say')

    class AccountStatus(models.TextChoices):
        ACTIVE = 'ACTIVE', _('Active')
        INACTIVE = 'INACTIVE', _('Inactive')
        SUSPENDED = 'SUSPENDED', _('Suspended')
        PENDING = 'PENDING', _('Pending')

    class ThemePreference(models.TextChoices):
        LIGHT = 'LIGHT', _('Light')
        DARK = 'DARK', _('Dark')
        SYSTEM = 'SYSTEM', _('System Default')

    # Core Fields
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(_('email address'), unique=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    
    # Personal Info
    gender = models.CharField(max_length=1, choices=Gender.choices, default=Gender.PREFER_NOT_TO_SAY)
    date_of_birth = models.DateField(null=True, blank=True)
    profile_image = models.ImageField(upload_to='profiles/avatars/', null=True, blank=True)
    
    # Location
    country = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    zip_code = models.CharField(max_length=20, blank=True, null=True)
    
    # Professional Info
    role = models.CharField(max_length=30, choices=Role.choices, default=Role.GUEST)
    department = models.CharField(max_length=100, blank=True, null=True)
    organization = models.CharField(max_length=100, blank=True, null=True)
    job_title = models.CharField(max_length=100, blank=True, null=True)
    
    # Status & Verification
    account_status = models.CharField(max_length=20, choices=AccountStatus.choices, default=AccountStatus.PENDING)
    email_verified = models.BooleanField(default=False)
    phone_verified = models.BooleanField(default=False)
    
    # Security & Auditing
    login_count = models.PositiveIntegerField(default=0)
    updated_date = models.DateTimeField(auto_now=True)
    password_changed_date = models.DateTimeField(null=True, blank=True)
    failed_login_attempts = models.PositiveIntegerField(default=0)
    account_locked = models.BooleanField(default=False)
    two_factor_enabled = models.BooleanField(default=False)
    
    # Preferences
    theme_preference = models.CharField(max_length=10, choices=ThemePreference.choices, default=ThemePreference.SYSTEM)
    language = models.CharField(max_length=20, default='en')
    time_zone = models.CharField(max_length=50, default='UTC')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    def __str__(self):
        return f"{self.email} ({self.get_role_display()})"
