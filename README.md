# Setlist · СУРПО

**Дмитриева Карина Александровна, группа 251-335**  
Московский политехнический университет

Шесть лабораторных работ по дисциплине «Системы управления разработкой программного обеспечения». В учебном проекте Setlist программа на Python складывает длительности треков и выводит время концерта в минутах и секундах.

## Исправленная история лабораторных работ

Актуальные коммиты исправленного комплекта находятся в ветке [`revised/main`](https://github.com/huhumann777/SURPO-Setlist/tree/revised/main), [граф истории](https://github.com/huhumann777/SURPO-Setlist/commits/revised/main/). Старые ветки, метки и отчёты сохранены без перезаписи; приведённые ниже старые отчёты относятся к первоначальной версии.

| ЛР | Тема | Актуальная метка | Коммит |
|---|---|---|---|
| 1 | Установка и первый коммит | `revised/lab1` | [`1b62c3e`](https://github.com/huhumann777/SURPO-Setlist/commit/1b62c3ec4190105c45a17199a4d2f42b67e5f222) |
| 2 | Ветвление | `revised/lab2` | [`eb83a86`](https://github.com/huhumann777/SURPO-Setlist/commit/eb83a867a99f181f19490dd20e92adaa21b9a6b4) |
| 3 | Слияние и разрешение конфликтов | `revised/lab3` | [`0ecc65c`](https://github.com/huhumann777/SURPO-Setlist/commit/0ecc65cf35d557f0709c757ba670bc7df3ee7e11) |
| 4 | Перебазирование и продвинутое слияние | `revised/lab4` | [`6ad9085`](https://github.com/huhumann777/SURPO-Setlist/commit/6ad9085f942c805043cf6b41b8a2a0ce3473cb7e) |
| 5 | Поиск ошибки и перенос исправления | `revised/lab5` | [`8f55914`](https://github.com/huhumann777/SURPO-Setlist/commit/8f559144dcf1b06b4495b55b3240c8e9ce71d709) |
| 6 | Взаимодействие с удалёнными репозиториями | `revised/lab6` | [`6fbaa55`](https://github.com/huhumann777/SURPO-Setlist/commit/6fbaa5596a63b87701ab9078a59ea685ee4a24ef) |

Новые ветки: `live-finale-90s`, `opening-jingle-30s`, `timecode-mmss`, `restore-last-track`, `minute-boundary-check`. Для исправленной версии метки `good`, `bad`, `defect` и другие имеют префикс `revised/`.

Проверка исправленной версии после клонирования:

```sh
git switch --track origin/revised/main
git log --graph --oneline --all
python3 setlist.py
python3 check.py
git bisect start revised/bad revised/good
git bisect run python3 check.py
git bisect reset
```

## Первоначальная версия

| № | Тема | Отчёт | Журнал Git | Метка |
|---|---|---|---|---|
| 1 | Установка и первый коммит | [PDF](Lab01.pdf) · [Word](Lab01.docx) | [Команды](Lab01.txt) | `lab1` |
| 2 | Ветвление | [PDF](Lab02.pdf) · [Word](Lab02.docx) | [Команды](Lab02.txt) | `lab2` |
| 3 | Слияние и разрешение конфликтов | [PDF](Lab03.pdf) · [Word](Lab03.docx) | [Команды](Lab03.txt) | `lab3` |
| 4 | Перебазирование и продвинутое слияние | [PDF](Lab04.pdf) · [Word](Lab04.docx) | [Команды](Lab04.txt) | `lab4` |
| 5 | Поиск ошибки и перенос исправления | [PDF](Lab05.pdf) · [Word](Lab05.docx) | [Команды](Lab05.txt) | `lab5` |
| 6 | Взаимодействие с удалёнными репозиториями | [PDF](Lab06.pdf) · [Word](Lab06.docx) | [Команды](Lab06.txt) | `lab6` |

## Запуск

Нужны Git и Python 3.6 или новее. Дополнительные библиотеки не требуются.

```sh
python3 setlist.py
python3 check.py
```

[Программа](setlist.py) выводит `7:10`. [Тесты](check.py) проверяют весь концерт, пустой список, один трек и переход через минуту. При успехе последняя строка содержит `OK`.

## История лабораторных работ

[Скачать полную историю Git](SURPO-Setlist.bundle). В файле сохранены шесть веток и пятнадцать меток. Идентификаторы коммитов совпадают с приведёнными в отчётах. Для восстановления истории выполните команды в папке с файлом.

```sh
git clone SURPO-Setlist.bundle Setlist-history
cd Setlist-history
git log --graph --oneline --all
git branch -a
git tag
```

Метки `lab1`–`lab6` указывают на соответствующие версии программы. Чтобы сравнить родителей коммита слияния и версии до и после перебазирования, выполните в Setlist-history следующие команды.

```sh
git log -1 --format="%h %p %s" lab3
git diff before-rebase lab4 -- setlist.py
git log --oneline -3 lab4
```

## Поиск ошибки

В чистой рабочей копии Setlist-history можно повторить автоматическую проверку из пятой работы.

```sh
git bisect start bad good
git bisect run python3 check.py
git bisect reset
```

Первый ошибочный коммит `086ef72` исключил из суммы финал длительностью 90 секунд. Исправление `5976ff6` перенесено в основную ветку командой `cherry-pick` как `0f55328`.

В шестой работе две роли воспроизведены локально. [Запрос на включение правки](request-pull.txt) сформирован командой `git request-pull`. Метка `proposal` отмечает предложенное изменение, а `accepted` — результат слияния.
