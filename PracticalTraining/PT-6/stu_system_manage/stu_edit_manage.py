#添加函数
def add_stu_info():
    name = input("请输入姓名：")
    stu_id = input("请输入学号：")
    age = input("请输入年龄：")
    stu_info = {"stu_name":name,"stu_id":stu_id,"stu_age":age}
    stu_list.append(stu_info)
    print("添加成功")

#浏览学生信息
def get_stu_info():
    for stu_info in stu_list:
        print("原始数据：",stu_info)
        #按格式输出：姓名，学号，年龄
        name = stu_info["stu_name"]
        stu_id = stu_info["stu_id"]
        age = stu_info["stu_age"]

#查询学生信息
def get_single_info(name):
    exist = False
    for stu_info in stu_list:
        if stu_info["stu_name"] == name:
            exist = True
            name = stu_info["stu_name"]
            stu_id = stu_info["stu_id"]
            age = stu_info["stu_age"]
            print("姓名：{}，学号：{}，年龄：{}".format(name,stu_id,age))
    if exist == False:
        print("{}学生信息不存在".format(name))     #不能放在循环体内

#修改学生信息
def modify_stu_info(name):
    exist = False
    for stu_info in stu_list:
        if stu_info["stu_name"] == name:
            exist = True
            stu_id = input("请输入要修改的学号：")
            age = input("请输入要修改的年龄：")
            stu_info["stu_id"] = stu_id
            stu_info["stu_age"] = age
            print("修改成功！")
    if exist == False:
        print("{}学生信息不存在".format(name))

#删除学生信息
stu_list = [{"stu_name":"张三","stu_id":1,"stu_age":18}]
def del_stu_info(name):
    exist = False
    for stu_info in stu_list:
        if stu_info["stu_name"] == name:
            exist = True
            stu_list.remove(stu_info)
            print("删除成功！")
    if exist == False:
        print("{}学生信息不存在".format(name))