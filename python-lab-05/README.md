# Лабораторная № 5. Множества и словари

Вариант 12 во всех трёх индивидуальных заданиях. Проверено на Python 3.14.0 в Windows, отладка выполнена в pdb.

[Задание](https://drive.google.com/file/d/1SOS5AHkd3S4LwpgHUKFc_sPhaIZ67pQz/view) · [Отчёт PDF](doc/report.pdf) · [Отчёт Word](doc/%D0%9B%D0%A05_Python_%D0%92%D0%B0%D1%80%D0%B8%D0%B0%D0%BD%D1%82_12_%D0%A5%D0%BE%D0%BB%D1%88%D0%B5%D0%B2%D0%BD%D0%B8%D0%BA%D0%BE%D0%B2%20%D0%9D%D0%B8%D0%BA%D0%B8%D1%82%D0%B0%20%D0%90%D0%BD%D0%B4%D1%80%D0%B5%D0%B5%D0%B2%D0%B8%D1%87.docx)

## Запуск

```powershell
py -3.14 set_operations.py
py -3.14 workers.py
py -3.14 individual_02.py
py -3.14 individual_03.py
py -3.14 verify.py
```

Задание 2 хранит словарь «бригада → общее число деталей». Сначала вводится число смен, затем обозначение бригады и число деталей для каждой смены, в конце порог. Все значения вводятся на отдельных строках.

Задание 3 хранит записи с полями name (строка), phone (строка), birth (список из трёх целых). Команды: add, list, select МЕСЯЦ, help и exit. При add дата вводится в формате ДД.ММ.ГГГГ.

[Проверки](results/checks.json) · [Трассировка](results/trace.json) · [Отладка](results/debug.txt)
