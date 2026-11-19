def print_info():
    print("欢迎访问学生信息管理系统，请按提示输入操作！")
    print("1.添加学生信息")
    print("2.删除学生信息")
    print("3.修改学生信息")
    print("4.查询学生信息")
    print("5.浏览学生信息")
    print("6.退出系统")
    input_num = input("请输入要操作的序号：")  # input输入的结果的类型是字符串
    return input_num
