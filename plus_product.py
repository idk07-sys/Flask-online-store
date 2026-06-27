from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

DB = 'shop.db'
conn = sqlite3.connect(DB)
cur = conn.cursor()

# Добавление товара в единую базу
cur.execute('INSERT INTO products (name, price, description, category) VALUES (?, ?, ?, ?)', 
           ('Ручка', 2400.0, 'гельевая синяя', 'other'))

# Удаление товара по ID
a = 0
cur.execute('DELETE FROM products WHERE id = ?', [a])

conn.commit()
conn.close()









# Вот **полный список всех изменений**, которые я внес в данной сессии:

# ## 1. ОБЪЕДИНЕНИЕ БАЗ ДАННЫХ (Основное изменение)

# **БЫЛО:**
# - 4 отдельных базы данных:
#   - `shop.db` (общая)
#   - `shoes.db` (обувь)
#   - `cloths.db` (одежда)
#   - `electronics.db` (электроника)

# **СТАЛО:**
# - 1 единая база данных `shop.db`
# - Добавлено поле `category` для разделения товаров

# ## 2. ИЗМЕНЕНИЯ В `main.py`

# ### 2.1. Структура таблицы:
# ```python
# # БЫЛО в каждой базе:
# CREATE TABLE products (
#     id INTEGER PRIMARY KEY,
#     name TEXT,
#     price REAL,
#     description TEXT
# )

# # СТАЛО в одной базе:
# CREATE TABLE products (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     name TEXT,
#     price REAL,
#     description TEXT,
#     category TEXT,           # ← ДОБАВЛЕНО
#     image_url TEXT
# )
# ```

# ### 2.2. Объединение данных:
# ```python
# # БЫЛО (разные базы):
# # shop.db: [('Футболка', 999.0, 'Хлопковая...'), ...]
# # shoes.db: [('Туфли', 4000.0, 'Классические...'), ...]
# # cloths.db: [('Кофта', 3500.0, 'Удобная...'), ...]
# # electronics.db: [('Монитор', 27000.0, 'Ips...'), ...]

# # СТАЛО (одна база с категориями):
# INSERT INTO products (name, price, description, category) VALUES
# ('Футболка', 999.0, 'Хлопковая, размер M', 'cloths'),
# ('Кроссовки', 3500.0, 'Спортивные, чёрные', 'shoes'),
# ('Часы', 2500.0, 'Электронные, с будильником', 'electronics'),
# ...
# ```

# ### 2.3. Удалены подключения к отдельным базам:
# ```python
# # УДАЛЕНО:
# SH = 'shoes.db'
# conn = sqlite3.connect(SH)
# # и аналогично для cloths.db, electronics.db

# # ОСТАЛОСЬ:
# DB = 'shop.db'  # единственная база
# ```

# ### 2.4. Исправление функции `Buy()`:
# ```python
# # БЫЛО (возвращал None при пустой корзине):
# def Buy():
#     if "cart" not in session:
#         session["cart"] = []
    
#     if session["cart"]:
#         # ... код ...
#         return render_template('index1.html', products=d)
#     # НЕТ RETURN ПРИ ПУСТОЙ КОРЗИНЕ!

# # СТАЛО (всегда возвращает ответ):
# def Buy():
#     if "cart" not in session:
#         session["cart"] = []
    
#     if session["cart"]:
#         # ... код ...
#         return render_template('index1.html', products=d)
#     else:
#         return render_template('index1.html', products=[])  # ← ДОБАВЛЕНО
# ```

# ### 2.5. Исправление функции `Reg()`:
# ```python
# # БЫЛО (нет обработки GET-запроса):
# def Reg():
#     if 'Email' in session:
#         return render_template("Akk.html", c=session['Email'])
    
#     name = request.form.get('Email')  # ОШИБКА: если GET-запрос
#     # ...

# # СТАЛО (добавлена проверка метода):
# def Reg():
#     if 'Email' in session:
#         return render_template("Akk.html", c=session['Email'])
    
#     if request.method == 'POST':  # ← ДОБАВЛЕНО
#         name = request.form.get('Email')
#         # ...
#         return render_template("Reg.html")
    
#     return render_template("Reg.html")  # ← ДОБАВЛЕНО для GET-запроса
# ```

# ### 2.6. Исправление функции `logout()`:
# ```python
# # БЫЛО (может вызвать ошибку):
# session.pop('Email')  # KeyError если 'Email' нет в сессии

# # СТАЛО (безопасно):
# session.pop('Email', None)  # ← ДОБАВЛЕН параметр default
# ```

# ### 2.7. Изменение маршрутов категорий:
# ```python
# # БЫЛО (разные базы):
# @app.route('/electronics')
# def electronics():
#     conn = sqlite3.connect(CS)  # electronics.db
#     cur.execute('SELECT name, price, description FROM products')

# # СТАЛО (одна база с фильтром):
# @app.route('/electronics')
# def electronics():
#     conn = sqlite3.connect(DB)  # shop.db
#     cur.execute('SELECT id, name, price, description FROM products WHERE category = "electronics"')
# ```

# ## 3. ИЗМЕНЕНИЯ В ШАБЛОНАХ HTML

# ### 3.1. `index3.html`, `sale.html`, `index1.html`, `tov.html`:

# **Исправлены индексы в циклах товаров:**
# ```html
# <!-- БЫЛО (неправильные индексы): -->
# <h3>{{ product[0] }}</h3>  <!-- Это id -->
# <p class="price">{{ product[1] }} ₽</p>  <!-- Это name -->
# <p>{{ product[2] or 'Без описания' }}</p>  <!-- Это price -->

# <!-- СТАЛО (правильные индексы): -->
# <h3>{{ product[1] }}</h3>  <!-- name -->
# <p class="price">{{ product[2] }} ₽</p>  <!-- price -->
# <p>{{ product[3] or 'Без описания' }}</p>  <!-- description -->
# ```

# ### 3.2. Добавлены заголовки категорий в `index3.html`:
# ```html
# {% if request.path == '/electronics' %}
#     <h2 class="category-title">🎮 Электроника</h2>
# {% elif request.path == '/cloths' %}
#     <h2 class="category-title">👕 Одежда</h2>
# {% elif request.path == '/shoes' %}
#     <h2 class="category-title">👟 Обувь</h2>
# {% endif %}
# ```

# ### 3.3. Исправлена опечатка в `index1.html`:
# ```html
# <!-- БЫЛО: -->
# <from action="/remove_from_cart/{{product[0]}}" method="POST">

# <!-- СТАЛО: -->
# <form action="/remove_from_cart/{{product[0]}}" method="POST">
# ```

# ## 4. ИЗМЕНЕНИЯ В `plus_product.py`

# **Обновлен для работы с одной базой:**
# ```python
# # БЫЛО (разные базы):
# conn = sqlite3.connect(SH)  # shoes.db
# conn = sqlite3.connect(CH)  # cloths.db
# conn = sqlite3.connect(CS)  # electronics.db

# # СТАЛО (одна база с категориями):
# conn = sqlite3.connect(DB)  # shop.db
# cur.execute('INSERT INTO products (name, price, description, category) VALUES (?, ?, ?, ?)', 
#            ('Ручка', 2400.0, 'гельевая синяя', 'other'))
# ```

# ## 5. СИНХРОНИЗАЦИЯ ВЫБОРА ПОЛЕЙ ВО ВСЕХ МАРШРУТАХ

# **Унифицированы SELECT-запросы:**
# ```python
# # ВО ВСЕХ маршрутах теперь выбирается 4 поля в одном порядке:
# cur.execute('SELECT id, name, price, description FROM products ...')
# # 0: id, 1: name, 2: price, 3: description
# ```

# ## 6. ДОБАВЛЕНА ОТЛАДОЧНАЯ ИНФОРМАЦИЯ

# ```python
# # В функции категорий добавлены print-ы для отладки:
# print("Электроника:", products)
# print("Одежда:", products)
# print("Обувь:", products)
# ```

# ## 7. ИТОГОВЫЕ ИЗМЕНЕНИЯ ПО КАТЕГОРИЯМ

# **Теперь категории работают так:**
# - `/electronics` → ТОЛЬКО товары с `category = "electronics"`
# - `/cloths` → ТОЛЬКО товары с `category = "cloths"`
# - `/shoes` → ТОЛЬКО товары с `category = "shoes"`
# - `/` (главная) → ВСЕ товары (без фильтра)

# ## РЕЗЮМЕ:

# 1. **Объединены 4 базы в 1** с добавлением поля категории
# 2. **Исправлены все ошибки возврата** из view-функций
# 3. **Синхронизированы индексы** в шаблонах
# 4. **Добавлена фильтрация по категориям**
# 5. **Исправлены мелкие ошибки** (опечатки, безопасный pop)
# 6. **Добавлена отладочная информация**
# 7. **Обновлен скрипт добавления товаров** для работы с новой структурой