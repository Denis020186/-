from django.shortcuts import render, redirect
from django.urls import reverse
import csv
from django.conf import settings
from django.core.paginator import Paginator


def index(request):
    return redirect(reverse('bus_stations'))


def bus_stations(request):
    # получите текущую страницу и передайте ее в контекст
    # также передайте в контекст список станций на странице
    # Чтение CSV файла
    bus_stations_list = []

    try:
        # Открываем CSV файл с правильной кодировкой
        with open(settings.BUS_STATION_CSV, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # Получаем нужные поля из строки
                station = {
                    'Name': row.get('Name', ''),
                    'Street': row.get('Street', ''),
                    'District': row.get('District', '')
                }
                # Добавляем только если есть данные
                if station['Name']:
                    bus_stations_list.append(station)
    except FileNotFoundError as e:
        print(f"Файл не найден: {e}")
    except Exception as e:
        print(f"Ошибка при чтении CSV: {e}")

    # Создаем пагинатор (10 элементов на страницу)
    paginator = Paginator(bus_stations_list, 10)

    # Получаем номер текущей страницы из GET-параметра
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    # Подготавливаем контекст
    context = {
        'bus_stations': page_obj.object_list,  # список станций на текущей странице
        'page': page_obj,  # объект страницы для пагинации
    }
    return render(request, 'stations/index.html', context)
