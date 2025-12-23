from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from polls import views as poll_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('polls.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
    path('polls/', include('polls.urls')),
    path('polls/question/<int:pk>/', poll_views.question_detail, name='question_detail'),
    path('polls/vote/<int:pk>/', poll_views.vote, name='vote'),
    path('polls/create/', poll_views.create_question, name='create_question'),
    path('accounts/', include('accounts.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

