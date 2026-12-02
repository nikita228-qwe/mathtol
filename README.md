# Mathtool

Консольное приложение для лабораторных работ № 1, № 2 и № 3. Требуется Python 3.12 или новее. Дополнительные библиотеки не нужны. Все команды выполняются из папки проекта.

```powershell
python mathtool.py --help
python mathtool.py solve -a 1 -b -3 -c 2
python mathtool.py stats --input numbers.txt
"4 1 5" | python mathtool.py stats
python mathtool.py series --func sqplus --eps 0.0001
python mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000
```

Команда `solve` без коэффициентов запрашивает их по очереди. Для ручного ввода в `stats` введите числа через пробел или на отдельных строках. Чтобы закончить ввод в Windows, нажмите Ctrl+Z, затем Enter.

У каждой команды есть собственная справка, например `python mathtool.py integrate --help`. Справка и результаты идут в stdout, ошибки — в stderr. Код возврата равен 0 при успехе, 1 при ошибке данных и 2 при ошибке разбора аргументов. В PowerShell код можно посмотреть командой `$LASTEXITCODE` сразу после запуска.

`mathtool.py` отвечает за запуск и вывод, `cli.py` описывает команды, а пакет `calc` выполняет расчёты. В `tests.txt` записаны команды проверки, входные данные и ожидаемые результаты.

## Лабораторная № 3

```powershell
python mathtool.py fill -c 20 --min -10 --max 10 --seed 1 -o small.txt
python mathtool.py sort -m bubble -i small.txt
python mathtool.py sort -m counting --order desc -i small.txt -o result.txt
python mathtool.py sort -m selection -i example.txt -o example_sorted.txt
python mathtool.py search -v 43 -i example_sorted.txt
```

Методы сортировки: `bubble`, `selection`, `insertion`, `counting`. Направление: `--order asc` (по умолчанию) или `--order desc`. Поиск принимает только массив по возрастанию. Внутри функции поиска индекс считается с нуля, а на экране позиция начинается с единицы. Если число отсутствует, сообщение идёт в stderr, код возврата — 1.

Без `--input` команды `sort` и `search` читают числа с клавиатуры. Разделители — пробельные символы и запятые. Пустая строка, строка из пробелов или EOF завершают ввод. Правила ввода `stats` сохранены.

Массив содержит от 1 до 1 000 000 целых чисел из диапазона −100..100. Искомое число — целое по модулю до 1000. Файлы читаются как UTF-8 с поддержкой BOM; записываются как UTF-8 одной строкой. Одинаковый `--seed` воспроизводит массив в используемой версии Python.

В `calc/arrays.py` находятся константы, генерация, проверки и двоичный поиск. В `calc/sorting.py` — четыре сортировки и словарь `METHODS`. Расчётные функции не читают ввод и не печатают сообщения. Каждая сортировка изменяет исходный список и возвращает `None`.

Время в stderr измеряется только вокруг сортировки, без чтения и записи файлов. В конце `tests.txt` приведены три замера каждого метода на 1000, 3000 и 10 000 элементах, средние значения и сравнение. Для повторения замеров каждый раз используйте исходный `array_*.txt`, а не уже отсортированный файл.

Для запуска через отладчик VS Code можно локально создать `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Mathtool: сортировка",
      "type": "debugpy",
      "request": "launch",
      "program": "${workspaceFolder}/mathtool.py",
      "cwd": "${workspaceFolder}",
      "console": "integratedTerminal",
      "args": ["sort", "-m", "bubble", "-i", "small.txt"]
    }
  ]
}
```

Папка `.vscode/` исключена из Git. Замеры времени выполняются из терминала без отладчика.

Для каждого размера массива хранится один отсортированный результат:
`sorted_1000.txt`, `sorted_3000.txt`, `sorted_10000.txt`.
Результаты всех четырёх методов были проверены на совпадение.
Дополнительные копии результатов и специальные тестовые файлы удалены.