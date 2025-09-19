import sqlite3
from datetime import datetime

def create_table():
    connection = sqlite3.connect('data_access/delivery.db')
    cursor = connection.cursor()
    cursor.execute("create table if not exists delivery (id integer primary key, product text, order_datetime text, status text, deliver_datetime text)")
    connection.commit()
    connection.close()

def save_order(id, product, order_datetime, status):
    connection = sqlite3.connect('data_access/delivery.db')
    cursor = connection.cursor()
    if status == "None":
        order_datetime = datetime.now().strftime("%H:%M:%S")
    cursor.execute("insert into delivery (id, product, order_datetime, status) values (?, ?, ?, ?)", [id.get(), product.get(), order_datetime, status.get()])
    connection.commit()
    connection.close()

def send_order(id, product, deliver_datatime, status):
    connection = sqlite3.connect('data_access/delivery.db')
    cursor = connection.cursor()
    if status == "delivery":
        deliver_datatime = datetime.now().strftime("%H:%M:%S")
    cursor.execute("insert into delivery (id, product, deliver_datatime, status) values (?, ?, ?, ?)", [id.get(), product.get(), deliver_datatime, status.get()])
    connection.commit()
    connection.close()

