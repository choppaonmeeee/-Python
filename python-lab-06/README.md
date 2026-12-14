# Лабораторная № 6. Функции

Вариант 12 во всех четырёх индивидуальных заданиях. Проверено на Python 3.14.0 в Windows, отладка выполнена в pdb.

[Задание](https://drive.google.com/file/d/1BsonMgoPpB4hFyM3K3AizSfHGr-C9dIs/view) · [Отчёт PDF](doc/report.pdf) · [Отчёт Word](doc/%D0%9B%D0%A06_Python_%D0%92%D0%B0%D1%80%D0%B8%D0%B0%D0%BD%D1%82_12_%D0%A5%D0%BE%D0%BB%D1%88%D0%B5%D0%B2%D0%BD%D0%B8%D0%BA%D0%BE%D0%B2%20%D0%9D%D0%B8%D0%BA%D0%B8%D1%82%D0%B0%20%D0%90%D0%BD%D0%B4%D1%80%D0%B5%D0%B5%D0%B2%D0%B8%D1%87.docx)

## Запуск

```powershell
py -3.14 geometry.py
py -3.14 median.py
py -3.14 workers.py
py -3.14 recursion.py
py -3.14 individual_01.py
py -3.14 individual_02.py
py -3.14 individual_03.py
py -3.14 individual_04.py
py -3.14 verify.py
```

В geometry.py введите название фигуры (rectangle, triangle, circle, cylinder) и размеры на отдельных строках. Для median.py введите числа в одну строку через пробелы, для recursion.py — целое число от 0 до 20.

В workers.py сначала введите отчётный год. Команды: add, list, select N, help, exit. При add введите имя, должность и год приёма на отдельных строках.

В пятой работе вариант 12 хранил людей и отбирал их по месяцу рождения. В шестой работе вариант 12 хранит записи студентов: name и group — строки, marks — список пяти целых оценок. При add введите имя, группу и пять оценок через пробел на трёх отдельных строках. Команда select без аргументов отбирает студентов со средним баллом строго выше 4.0. Остальные индивидуальные программы запускают демонстрации без ввода.

[Проверки](results/checks.json) · [Трассировка](results/trace.json) · [Отладка](results/debug.txt)
