from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
    # можете добавить свои рецепты ;)
}

# Напишите ваш обработчик. Используйте DATA как источник данных
# Результат - render(request, 'calculator/index.html', context)
# В качестве контекста должен быть передан словарь с рецептом:
# context = {
#   'recipe': {
#     'ингредиент1': количество1,
#     'ингредиент2': количество2,
#   }
# }


def recipe_view(request, dish_name):
    # Получаем рецепт по названию блюда
    recipe = DATA.get(dish_name)

    if not recipe:
        # Если рецепт не найден, возвращаем пустой словарь
        context = {'recipe': {}}
        return render(request, 'calculator/index.html', context)

    # Копируем рецепт, чтобы не изменять оригинальные данные
    recipe_copy = recipe.copy()

    # Получаем количество порций из GET-параметра
    servings = request.GET.get('servings')

    if servings:
        try:
            servings = int(servings)
            if servings > 0:
                # Умножаем все ингредиенты на количество порций
                for ingredient in recipe_copy:
                    recipe_copy[ingredient] = recipe_copy[ingredient] * servings
        except ValueError:
            # Если не удалось преобразовать в число, используем 1 порцию
            pass

    context = {
        'recipe': recipe_copy
    }

    return render(request, 'calculator/index.html', context)
