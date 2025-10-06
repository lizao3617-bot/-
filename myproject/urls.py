from django.contrib import admin
from django.urls import path, include
from blog import views  # Импортируем views из приложения blog

urlpatterns = [
    # Корневой URL ведет на главную страницу блога
    path('', views.home, name='home'),  # ← ДОБАВЬТЕ ЭТУ СТРОКУ

    path('admin/', admin.site.urls),
    path('blog/', include('blog.urls')),
]