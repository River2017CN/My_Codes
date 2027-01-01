"""
要进行测试，
请在本机（localhost）部署MySQL服务器，
且密码和用户名均为root，
端口保持默认（3306）。
建立名为”stu“的数据库，
并建立表。
建表语句：
USE stu;
DROP TABLE IF EXISTS stu_info;
CREATE TABLE stu_info (
    userName VARCHAR(50),
    stu_age INT,
    stu_id INT
);

"""
import pymysql

def print_info():
    print("欢迎访问学生信息管理系统，请按提示输入操作！")
    print("1.添加学生信息")
    print("2.删除学生信息")
    print("3.修改学生信息")
    print("4.查询学生信息")
    print("5.浏览学生信息")
    print("6.退出系统")
    input_num = input("请输入要操作的序号：")
    return input_num

def db():
    db = pymysql.connect(host="127.0.0.1",port=3306,user="root",password="root",database="stu",charset="utf8mb4")
    return db

def add_new_info():
    conn = db()
    cursor = conn.cursor()
    name = input("请输入姓名：")
    stu_id = input("请输入学号：")
    stu_age = input("请输入年龄：")
    sql = "INSERT INTO stu_info(userName,stu_id,stu_age) VALUES (%s,%s,%s)"
    try:
        cursor.execute(sql,(name,stu_id,stu_age))
        conn.commit()
        print("添加成功")
    except Exception as err:
        conn.rollback()
        print(err)
    conn.close()

def del_info():
    conn = db()
    cursor = conn.cursor()
    name = input("请输入要删除的人员姓名：")
    sql = "delete from stu_info where userName =%s"
    try:
        cursor.execute(sql,(name))
        conn.commit()
        print("删除成功")
    except Exception as err:
        conn.rollback()
        print(err)
    conn.close()

def modify_info():
    conn = db()
    cursor = conn.cursor()
    name = input("请输入要修改的人员姓名：")
    age = int(input("请输入要修改的年龄："))
    stu_id = input("请输入要更新的学号：")
    sql = "UPDATE stu_info SET stu_age = %s,stu_id=%s where userName =%s"
    try:
        cursor.execute(sql,(age,stu_id,name))
        conn.commit()
        print("修改成功")
    except Exception as err:
        conn.rollback()
        print(err)
    conn.close()

def search_info():
    conn = db()
    cursor = conn.cursor()
    search_name = input("请输入要查询的人员姓名：")
    sql = "select * from stu_info where userName =%s"
    try:
        cursor.execute(sql,(search_name))
        results = cursor.fetchall()
        for row in results:
            userName = row[0]
            age = row[1]
            stu_id = row[2]
            print("姓名=%s，年龄=%d，学号=%s" % \
                  (userName,age,stu_id))
    except Exception as err:
        print(err)
    conn.close()

def print_all_info():
    conn = db()
    cursor = conn.cursor()
    sql = "select * from stu_info"
    try:
        cursor.execute(sql)
        results = cursor.fetchall()
        for row in results:
            userName = row[0]
            age = row[1]
            stu_id = row[2]
            print("姓名=%s，年龄=%d，学号=%s" % \
                  (userName, age, stu_id))
    except Exception as err:
        print(err)
    conn.close()

def load_data():
    conn = db()
    cursor = conn.cursor()
    sql = "select * from stu_info"
    try:
        cursor.execute(sql)
        results = cursor.fetchall()
        for row in results:
            userName = row[0]
            age = row[1]
            stu_id = row[2]
            print("姓名=%s，年龄=%d，学号=%s" % \
                  (userName, age, stu_id))
    except Exception as err:
        print(err)
    conn.close()

def main():
    load_data()
    while True:
        num = print_info()
        if num == "1":
            add_new_info()
        elif num == "2":
            del_info()
        elif num == "3":
            modify_info()
        elif num == "4":
            search_info()
        elif num == "5":
            print_all_info()
        elif num == "6":
            break
        else:
            print("输入有误，请重新输入...")

if __name__ == "__main__":
    main()

