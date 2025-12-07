"""recipes URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path
from calculator.views import recipe_view

def home(request):
    from django.http import HttpResponse
    html = """
    <html>
    <body>
        <h1>Добро пожаловать в сервис рецептов!</h1>
        <p>Доступные рецепты:</p>
        <ul>
            <li><a href="/omlet/">Омлет</a></li>
            <li><a href="/pasta/">Паста с сыром</a></li>
            <li><a href="/buter/">Бутерброд</a></li>
        </ul>
        <p>Добавьте <code>?servings=ЧИСЛО</code> к URL для изменения количества порций</p>
        <p>Пример: <a href="/omlet/?servings=4">Омлет на 4 порции</a></p>
    </body>
    </html>
    """
    return HttpResponse(html)

urlpatterns = [
    # здесь зарегистрируйте вашу view-функцию
    path('', home),  # Главная страница
    path('<str:dish_name>/', recipe_view, name='recipe'),  # Страницы рецептов
]
