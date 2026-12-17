# Student to Genius Project

## Описание проекта
Учебный проект по разработке RPG-системы прокачки персонажа («От студента до гения»).

## Инструкция по запуску
1. Откройте ноутбуки из папки `src/` в Google Colab или запустите Python-скрипты локально.

## Скриншоты и графики
*(Здесь будут размещены графики из папки `assets/`)*

%%writefile index.html
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Student to Genius</title>
</head>
<body>
    <h1>Student to Genius Project</h1>
    <p>Статистика и материалы проекта находятся в папках src/, data/ и assets/.</p>
</body>
</html>

### Блок 1: Стартовые характеристики
![Характеристики](assets/stats_chart.png)
- [x] Задания 1–9 выполнены

### Блок 2: Дерево решений
![Дерево решений](assets/decision_tree.png)
- [x] Задания 10–18 выполнены

### Блок 3: Симуляция и стратегии
![Прогресс](assets/semester_progress.png)
![Стратегии](assets/strategies_comparison.png)
- **Вывод (Задание 27):** Стратегия «Интенсив» даёт наивысший средний уровень за счёт большого прироста XP, а «Баланс» обеспечивает наиболее стабильный рост без провалов.
- [x] Задания 19–27 выполнены

### Блок 4: Арсенал гения и алгоритмы
![Граф навыков](assets/skill_graph.png)
![Сетка инвентаря](assets/inventory_grid.png)

## 🏗️ Архитектура системы (Задание 36)

```mermaid
classDiagram
    class Student {
        +String имя
        +int уровень
        +int опыт
        +dict характеристики
        +dict навыки
        +dict база_знаний
    }
    class Inventory {
        +int rows
        +int cols
        +list grid
        +list items
        +add_item(Tool)
        +remove_item(String)
        +use_item(String)
    }
    class Tool {
        +String name
        +int width
        +int height
        +String bonus_text
        +use()
    }
    Student "1" --> "1" Inventory : владеет
    Inventory "1" *-- "*" Tool : хранит
```
- [x] Задания 28–36 выполнены
