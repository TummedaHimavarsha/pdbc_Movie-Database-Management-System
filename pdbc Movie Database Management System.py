import pymysql

try:
    conn=pymysql.connect(
        host="localhost",
        user="root",
        password="pinkychinnu200"
    )
    print("connection is established successsfully")
except Exception as e:
    print("connection failed",e)
cursor=conn.cursor()

try:
    cursor.execute("create database if not exists Movies")
    print("yes successfully the database is created")
except Exception as e:
    print("sorry the database is not created",e)

def createTable():
    try:
        cursor.execute("use Movies")
        cursor.execute("""create table films (sno int primary key auto_increment,
        film_name varchar(20),
        year int,
        hero varchar(20),
        comedian varchar(20))""")
        print("created a table successfully")
    except Exception as e:
        print("not created a table",e)
def insert_data():
    try:
        film_name=input("enter the film name: ")
        year=int(input("enter the year released: "))
        hero=input("enter the hero name: ")
        comedian=input("enter the name of the comedian: ")
        cursor.execute("use movies")
        query="""insert into films (film_name,year,hero,comedian) values(%s,%s,%s,%s)"""
        values=(film_name,year,hero,comedian)
        cursor.execute(query,values)
        conn.commit()

        print("data is inserted successfully")
    except Exception as e:
        print("cannot insert data due to an error: ",e)
def insert_multiple_data():
    try:
        cursor.execute("use movies")
        values=[ ('Bahubali', 2015, 'Prabhas', 'Brahmanandam'),
    ('KGF', 2018, 'Yash', 'Raghu Nidudhur'),
    ('Pokiri', 2006, 'Mahesh Babu', 'Ali')]
        query="""insert into films (film_name,year,hero,comedian) values(%s,%s,%s,%s)"""
        cursor.executemany(query,values)
        conn.commit()
        print("successfully inserted multiple data")
    except Exception as e:
        print("sorry not inserted: ",e)
def update():
    try:
        cursor.execute("use movies")
        year=int(input("enter the year: "))
        comedian=input("enter name: ")
        query="""update films set year=%s where comedian=%s"""
        values=(year,comedian)
        cursor.execute(query,values)
        conn.commit()
        print("updated succesfully")
    except Exception as e:
        print("cannot update: ",e)
        
def main():
    print("choose 1 to create a table")
    ip=int(input("enter a number: "))
    if ip==1:
        createTable()
    elif ip==2:
        insert_data()
    elif ip==3:
        insert_multiple_data()
    elif ip==4:
        update()
main()

