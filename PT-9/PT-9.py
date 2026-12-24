try:
    import os

    stu_list = []


    def print_info():
        print("欢迎访问学生信息管理系统，请按提示输入操作！")
        print("1.添加学生信息")
        print("2.删除学生信息")
        print("3.修改学生信息")
        print("4.查询学生信息")
        print("5.浏览学生信息")
        print("6.保存数据")
        print("7.退出系统")
        input_num = input("请输入要操作的序号：")
        return input_num


    def add_new_info():
        global stu_list
        name = input("请输入姓名：")
        stu_id = input("请输入学号：")
        stu_age = input("请输入年龄：")
        for temp_info in stu_list:
            if temp_info['stu_name'] == name:
                print("此用户名已经被占用，请重新输入")
                return
        info = {}
        info["stu_name"] = name
        info["stu_id"] = stu_id
        info["stu_age"] = stu_age
        stu_list.append(info)


    def del_info():
        global stu_list
        del_num = int(input("请输入要删除的序号："))
        if 0 <= del_num < len(stu_list):
            del_flag = input("你确定要删除么？请输入 yes/no ：")
            if del_flag == "yes":
                del stu_list[del_num]
        else:
            print("输入序号有误，请重新输入")


    def modify_info():
        global stu_list
        modify_num = int(input("请输入要修改的序号："))
        if 0 <= modify_num < len(stu_list):
            print("你要修改的信息是：")
            print("name:%s,stu_id:%s,stu_age:%s" % (stu_list[modify_num]['stu_name'], stu_list[modify_num]['stu_id'],
                                                    stu_list[modify_num]['stu_age']))
            stu_list[modify_num]['stu_name'] = input("请输入新的姓名：")
            stu_list[modify_num]['stu_id'] = input("请输入新的学号：")
            stu_list[modify_num]['stu_age'] = input("请输入新的年龄：")
        else:
            print("输入序号有误，请重新输入")


    def search_info():
        search_name = input("请输入要查询的学生姓名：")
        for temp_info in stu_list:
            if temp_info in stu_list:
                if temp_info['stu_name'] == search_name:
                    print("查询到的信息如下：")
                    print("学生姓名：%s，学号：%s，年龄：%s" % (temp_info['stu_name'], temp_info['stu_id'],
                                                           temp_info['stu_age']))
                    break
        else:
            print("没有您要找的信息...")


    def print_all_info():
        print("序号\t 姓名\t\t 学号\t\t 年龄")
        i = 0
        for temp in stu_list:
            print("%d\t%s\t\t%s\t\t%s" % (i, temp['stu_name'], temp['stu_id'], temp['stu_age']))
            i += 1


    def save_data():
        f = open("stu_info.txt", "w")
        f.write(str(stu_list))
        f.close()


    def load_data():
        global stu_list
        f = open("stu_info.txt", "r")
        content = f.read()
        stu_list = eval(content)
        f.close()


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
                save_data()
            elif num == "7":
                exit_flag = input("确定要退出么？确认请输入yes，否则不退出：")
                if exit_flag == "yes":
                    os.system("cls" if os.name == "nt" else "clear")
                    break
            else:
                print("输入有误，请重新输入...")

    main()
except Exception as ex:
    from traceback import print_tb
    from  datetime import datetime
    log = open('file_log.txt','a')
    x = datetime.today()
    print('\n 出错了：')
    print('日期时间“',x)
    print('出错信息：',ex)
    print('跟踪信息：')
    print_tb(ex.__traceback__)
    print('\n 出错了：',file=log)
    print('日期时间：',x)
    print('出错信息：',ex.args[0],file=log)
    print('跟踪信息：',file=log)
    print_tb(ex.__traceback__,file=log)
    log.close()
    print('发生错误，系统退出')