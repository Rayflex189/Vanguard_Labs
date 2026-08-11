from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, LoginHistory

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('email', 'username', 'role', 'company', 'is_staff', 'is_deactivated', 'created_at')
    list_filter = ('role', 'is_staff', 'is_superuser', 'is_deactivated', 'two_factor_enabled')
    search_fields = ('email', 'username', 'first_name', 'last_name', 'company')
    ordering = ('-created_at',)
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Agency Role & Profile', {
            'fields': ('role', 'avatar', 'phone', 'company', 'bio')
        }),
        ('Security & Preferences', {
            'fields': ('two_factor_enabled', 'social_provider', 'email_verified', 'is_deactivated', 'notify_email', 'notify_in_app')
        }),
    )


@admin.register(LoginHistory)
class LoginHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'ip_address', 'timestamp')
    list_filter = ('timestamp',)
    search_fields = ('user__email', 'ip_address')
    readonly_fields = ('user', 'ip_address', 'user_agent', 'timestamp')
