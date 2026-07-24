from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    # Send the site root to the notifications API so / no longer returns 404.
    path('', RedirectView.as_view(url='/api/notifications/', permanent=False)),
    path('admin/', admin.site.urls),
    path('api/auth/', include('users.accounts.urls')),
    path('api/profiles/', include('users.student_profile.urls')),
    path('api/crew/', include('crew.urls')),
    path('api/notifications/', include('notifications.urls')),
]