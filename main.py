from flask import Flask, render_template, request, session, url_for, redirect
from datetime import timedelta
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'super_secret_key_123' 
app.permanent_session_lifetime = timedelta(minutes=1)

UPLOAD_FOLDER = 'static/photos'
AVATAR_NAME = 'avatar'

DB = 'shop.db'

# Создаем единую базу данных с категориями
# conn = sqlite3.connect(DB)
# cur = conn.cursor()
# cur.execute('''
#          CREATE TABLE IF NOT EXISTS products (
#              id INTEGER PRIMARY KEY AUTOINCREMENT,
#              name TEXT,
#              price REAL,
#              description TEXT,
#              category TEXT
#          )
# ''')

# Заполняем товары с категориями
# cur.executemany('INSERT INTO products (name, price, description, category) VALUES (?, ?, ?, ?)', [
#         ('Футболка', 999.0, 'Хлопковая, размер M', 'cloths'),
#         ('Кроссовки', 3500.0, 'Спортивные, чёрные', 'shoes'),
#         ('Часы', 2500.0, 'Электронные, с будильником', 'electronics'),
#         ('Монитор', 27000.0, 'Ips, 240гц', 'electronics'),
#         ('Тетрадь', 68.0, 'В клетку, 36 листов', 'other'),
#         ('Туфли', 4000.0, 'Класические, лакированные', 'shoes'),
#         ('Шлепки', 900.0, 'Легкие', 'shoes'),
#         ('Тапочки', 1200.0, 'Мягкие и теплые', 'shoes'),
#         ('Туфли на каблуке', 6800.0, 'Вечерние, лакированные', 'shoes'),
#         ('Кофта', 3500.0, 'Удобная, теплая, размер L', 'cloths'),
#         ('Джинсы', 2500.0, 'Широкие, черные', 'cloths'),
#         ('Носки', 500.0, 'Белые', 'cloths'),
#         ('Платье', 9800.0, 'Вечернее, размер S', 'cloths'),
#         ('Видекарта', 49000.0, 'Nvidia, RTX 40XX', 'electronics'),
#         ('Телефон', 25000.0, 'Быстрый, большая батарея', 'electronics'),
#         ('Наушники', 3500.0, 'Белые, чистый звук', 'electronics'),
#         ('Клавиатура', 9800.0, 'механическая, радиоканал, 75%', 'electronics')
#     ])

#   

PH = 'photo.db'
conn = sqlite3.connect(PH)
cur = conn.cursor()
cur.execute('''
    CREATE TABLE IF NOT EXISTS  product (
           id INTEGER PRIMARY KEY AUTOINCREMENT,
           photo TEXT)
''')
conn.commit()

@app.route('/h')
def menu():
    return render_template('index.html', Name = "Клавиатура", cena = "4800p", gg = "https://www.evopc.ru/upload/iblock/56f/izobrazhenie_2025_01_16_144100229.png", Name1 = "Наушники", cena1 = "18 000p", gg1 = "https://smartpresent.ru/wp-content/uploads/2023/07/h633bt-2-scaled-e1689774785600.jpg", Name2 = "Монитор", cena2 = "46 000p", gg2 = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSsROHPurILVzVNJ3vJS92SC95EQY3FBe2bwA&s", Name3 = "Чехол", cena3 = "500p", gg3 = "https://iceapple.ru/image/catalog/!%D1%87%D0%B5%D1%85%D0%BE%D0%BB15/goluboysvetlo.png", Name4 = "Телефон", cena4 = "2500p", gg4 = "https://goodcom.ru/loaded/catalog/goods/thumbs/90ecbeb5a09202349cea8cc3a37639b8.jpg", Name5 = "Видеокарта", cena5 = "350 000p", gg5 = "https://asset.msi.com/resize/image/global/product/product_17370916201066862fdd40c1684b21efd85a394ab1.png62405b38c58fe0f07fcef2367d8a9ba1/1024.png", Name6 = "Мышь", cena6 = "2800p", gg6 = "https://dobuy.ru/upload/iblock/ace/jhrcth6mg3hjs0uclhw354unb20gng9n.jpg", Name7 = "Коврик для мыши", cena7 = "2500p", gg7 = "https://cdn1.technopark.ru/technopark/photos_resized/product/1000_1000/768170/1_768170.jpg")

@app.route('/Buy')
def Buy():
    if "cart" not in session:
        session["cart"] = []

    if session["cart"]:
        conn = sqlite3.connect(DB)
        cur = conn.cursor()
        cart_ids = session["cart"]
        placeholders = ','.join(['?' for _ in cart_ids])
        query = f'SELECT id, name, price, description FROM products WHERE id IN ({placeholders})'
        cur.execute(query, cart_ids)
        d = cur.fetchall()
        conn.close()
        return render_template('index1.html', products=d)
    else:
        return render_template('index1.html', products=[])

@app.route('/remove_from_cart/<id>', methods=['POST'])
def remove_from_cart(id):
    if "cart" in session and id in session["cart"]:
        rs = session["cart"]
        rs.remove(id)
        session["cart"] = rs

    return redirect(url_for('Buy'))

@app.route('/Reg')
def Regist():
    if 'Email' in session:
        return render_template("Akk.html", c=session['Email'])
    else:
        return render_template("Reg.html")

@app.route('/Akk', methods=['GET', 'POST'])
def Reg():
    if 'Email' in session:
        return render_template("Akk.html", c=session['Email'])

    if request.method == 'POST':
        name = request.form.get('Email')
        password = request.form.get('password')
        username = request.form.get('uname')

        conn = sqlite3.connect('akk.db')
        cur = conn.cursor()

        cur.execute('''CREATE TABLE IF NOT EXISTS akk(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT,
                Email TEXT,
                password TEXT
        );''')
        conn.commit()

        cur.execute('SELECT * FROM akk WHERE Email = ?', [name])
        d = cur.fetchall()

        conn = sqlite3.connect(PH)
        cur = conn.cursor()
        cur.execute('SELECT * FROM product')
        m = cur.fetchall()

        if not d:
            return render_template("Reg.html")
        else:
            if password == d[0][3]:
                session.permanent = True
                session['Email'] = name
                return render_template("Akk.html", c=name, products = m)

    return render_template("Reg.html")

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['avatar']
    print(file.filename)
    l = file.filename.split('.')[-1]
    data = datetime.now().strftime('%Y%m%d_%H%M%S')
    print(data)

    if file:
        file.save(os.path.join(UPLOAD_FOLDER, data+"."+l))
        k = "/"+UPLOAD_FOLDER+"/" + data +"."+l
        conn = sqlite3.connect(PH)
        cur = conn.cursor()
        cur.execute('INSERT INTO product (photo) VALUES (?)', [k])
        conn.commit()
    return redirect(url_for('Akk'))

@app.route('/Ak', methods=['POST'])
def Akk():
    name = request.form.get('Email')
    password = request.form.get('password')
    username = request.form.get('uname')

    conn = sqlite3.connect('akk.db')
    cur = conn.cursor()

    cur.execute('''CREATE TABLE IF NOT EXISTS akk(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            Email TEXT,
            password TEXT
    );''')
    conn.commit()

    cur.execute('INSERT INTO akk(username, Email, password) VALUES (?, ?, ?)', [username, name, password])
    conn.commit()
    
    return render_template("Reg.html")

@app.route('/electronics')
def electronics():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    # ТОЛЬКО электроника
    cur.execute('SELECT id, name, price, description FROM products WHERE category = "electronics"')
    products = cur.fetchall() 
    print("Электроника:", products)  # Добавим отладку
    conn.close()
    return render_template('index3.html', products=products)

@app.route('/cloths')
def cloths():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    # ТОЛЬКО одежда
    cur.execute('SELECT id, name, price, description FROM products WHERE category = "cloths"')
    products = cur.fetchall() 
    print("Одежда:", products)  # Добавим отладку
    conn.close()
    return render_template('index3.html', products=products)

@app.route('/shoes')
def shoes():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    # ТОЛЬКО обувь
    cur.execute('SELECT id, name, price, description FROM products WHERE category = "shoes"')
    products = cur.fetchall() 
    print("Обувь:", products)  # Добавим отладку
    conn.close()
    return render_template('index3.html', products=products)

@app.route('/')
def index():
    if "cart" not in session:
        session["cart"] = []
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    # ВСЕ товары (без фильтра)
    cur.execute('SELECT id, name, price, description FROM products')
    products = cur.fetchall() 
    conn.close()
    return render_template('sale.html', products=products)

@app.route('/logout')
def logout():
    session.pop('Email', None) 
    return redirect(url_for('Reg'))

@app.route('/cart/<id>')
def indexId(id):
    k = session.get("cart", [])
    k.append(id)
    session["cart"] = k
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host="0.0.0.0", debug=True)

#    https://codepen.io/vzkagyhr-the-scripter/pen/ByjxeeX?editors=1000
#    https://codepen.io/vzkagyhr-the-scripter/pen/ByjxeeX?editors=1000
#    https://t.me/V_K_inf
#    https://disk.yandex.ru/d/MThqbq7Laz0KxQ
#    https://disk.yandex.ru/d/J-IP9yotbWAYxA
#    https://codepen.io/vzkagyhr-the-scripter/pen/ByoqyNV?editors=1000 - геолокация
#    https://codepen.io/vzkagyhr-the-scripter/pen/YPyJKpd?editors=1000 - уведомление