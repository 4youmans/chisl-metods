# Численные методы · 4youmans

Самостоятельная подборка конспектов, программ и графиков по численным методам.

## Занятия

| № | Тема | Конспект | Практика |
|---|---|---|---|
| 1 | Погрешности и округление | [Конспект](lesson_01/class/1.md) | [Практика](lesson_01/homework/hw-1.py) |
| 2 | Устойчивость алгоритма | [Конспект](lesson_02/class/2.md) | [Практика](lesson_02/homework/hw-2.py) |
| 3 | Массивы NumPy | [Конспект](lesson_03/class/3.md) | [Практика](lesson_03/homework/hw-3.py) |
| 4 | Измерение времени | [Конспект](lesson_04/class/4.md) | [Практика](lesson_04/homework/demo.py) |
| 5 | Векторизация | [Конспект](lesson_05/class/5.md) | [Практика](lesson_05/homework/hw-5.py) |
| 6 | Коллекции и измерения памяти | [Конспект](lesson_06/class/6.md) | [Практика](lesson_06/homework/hw-6.py) |
| 7 | Матрицы | [Конспект](lesson_07/class/7.md) | [Практика](lesson_07/homework/demo.py) |
| 8 | Метод бисекции | [Конспект](lesson_08/class/8.md) | [Практика](lesson_08/homework/hw-8.py) |
| 9 | Линейные системы | [Конспект](lesson_09/class/9.md) | [Практика](lesson_09/homework/demo.py) |
| 10 | Метод Гаусса | [Конспект](lesson_10/class/10.md) | [Практика](lesson_10/homework/hw-10.py) |
| 11 | Метод Якоби | [Конспект](lesson_11/class/11.md) | [Практика](lesson_11/homework/hw-11.py) |
| 12 | Интерполяция | [Конспект](lesson_12/class/12.md) | [Практика](lesson_12/homework/hw-12.py) |
| 13 | Аппроксимация | [Конспект](lesson_13/class/13.md) | [Практика](lesson_13/homework/demo.py) |

## Запуск

Нужен Python 3.10+ и NumPy. Из корня репозитория

```text
python -m pip install -r requirements.txt
python lesson_08/homework/hw-8.py
python -m unittest discover -s tests
```

Скрипты с графиками сохраняют SVG в папку `screenshots` рядом с собой. Графики строятся по вычисленным данным. Результаты замеров времени зависят от компьютера.

## Графики и отчёты

- [Погрешность квадратных корней](lesson_01/homework/README.md)
- [Вычисление 1 − cos(x)](lesson_02/homework/README.md)
- [Поиск в коллекциях и память](lesson_06/homework/README.md)
- [Бисекция](lesson_08/homework/README.md)
- [Сходимость Якоби](lesson_11/homework/README.md)
- [Интерполяция](lesson_12/homework/README.md)
- [Аппроксимация](lesson_13/homework/README.md)

## Происхождение

Темы и состав занятий сверены с [подборкой Lapindos](https://github.com/Lapindos/chisl-metods). Конспекты, реализации и графики подготовлены заново. Для занятий без отдельной сдачи добавлены демонстрации. Учебные данные в демонстрациях указаны в коде.
