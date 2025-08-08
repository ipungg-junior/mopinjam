from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Users

class UserAdmin(BaseUserAdmin):
    model = Users
    list_display = ('number_phone', 'role', 'is_staff', 'is_active')
    list_filter = ('role', 'is_active')
    fieldsets = (
        (None, {'fields': ('number_phone', 'pin', 'password')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
        ('Role', {'fields': ('role',)}),
        ('OTP', {'fields': ('otp_code', 'otp_expired')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('number_phone', 'pin', 'password1', 'password2', 'role', 'is_active', 'is_staff')}
        ),
    )
    search_fields = ('number_phone',)
    ordering = ('number_phone',)

admin.site.register(Users, UserAdmin)
