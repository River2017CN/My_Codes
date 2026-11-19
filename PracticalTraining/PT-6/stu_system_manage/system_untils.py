import stu_info_manage
import stu_edit_manage
def main():
    while True:
        input_num = stu_info_manage.print_info()
        #程序判断1-6，输入其他字符应该要进行提示
        if input_num == "1":
            print("执行添加操作")
            stu_edit_manage.add_stu_info()
        elif input_num == "2":
            print("执行删除操作")
            name = input("请输入要删除的学生姓名：")
            stu_edit_manage.del_stu_info(name)
        elif input_num == "3":
            print("执行修改操作")
            name = input("请输入要修改的学生姓名：")
            stu_edit_manage.modify_stu_info(name)
        elif input_num == "4":
            print("执行查询操作")
            name = input("请输入要查询的学生姓名：")
            stu_edit_manage.get_single_info(name)
        elif input_num == "5":
            print("执行浏览操作")
            stu_edit_manage.get_stu_info()
        elif input_num == "6":
            break
        else:
            print("字符输入错误，请按提示输入！")

if __name__ == "__main__":
    main()
