#-*-coding:utf-8-*-
#学生信息管理系统，用类进行处理，数据保存在列表中。
#数据初值写在列表中，列表中嵌套字典，单个学生数据使用字典存储。
class stuInfoSystem:
    def __init__(self): #__init__是类的初始化参数
        #self表示自身，类中其他函数就可以调用初始化函数的数据
        self.stu_list=[{"stu_name":"小明","stu_id":1,"stu_age":18}]

    #提示信息，提示函数：
    def print_info(self):
        #打印提示信息并返回输入信息
        print("欢迎访问学生信息管理系统，请按提示输入操作！")
        print("1.添加学生信息")
        print("2.删除学生信息")
        print("3.修改学生信息")
        print("4.查询学生信息")
        print("5.浏览学生信息")
        print("6.退出系统")
        input_num = input("请输入要操作的序号：")
        return input_num

    #添加函数
    def add_stu_info(self):
        name = input("请输入姓名：")
        stu_id = input("请输入学号：")
        age = input("请输入年龄：")
        stu_info = {"stu_name": name, "stu_id": stu_id, "stu_age": age}
        self.stu_list.append(stu_info)
        print("添加成功")

    #浏览学生信息
    def get_stu_info(self):
        for stu_info in self.stu_list:
            print(stu_info)
            name = stu_info["stu_name"]
            stu_id = stu_info["stu_id"]
            age = stu_info["stu_age"]
            print("姓名：{}，学号：{}，年龄：{}".format(name,stu_id,age))

    #查询学生信息
    def get_single_info(self,name):
        exist = False
        for stu_info in self.stu_list:
            if stu_info["stu_name"] == name:
                exist = True
                name = stu_info["stu_name"]
                stu_id = stu_info["stu_id"]
                age = stu_info["stu_age"]
                print("姓名：{}，学号：{}，年龄：{}".format(name, stu_id, age))
        if exist == False:
            print("{}学生信息不存在".format(name))  # 不能放在循环体内
        #使用for else实现判断

    #修改学生信息
    def modify_stu_info(self,name):
        exist = False
        for stu_info in self.stu_list:
            if stu_info["stu_name"] == name:
                exist = True
                stu_id = input("请输入要修改的学号：")
                age = input("请输入要修改的年龄：")
                stu_info["stu_id"] = stu_id
                stu_info["stu_age"] = age
                print("修改成功！")
        if exist == False:
            #如果无此学生数据，提示学生信息不存在
            print("{}学生信息不存在".format(name)) #不能放在循环体内

    #删除学生信息
    def del_stu_info(self,name):
        exist = False
        for stu_info in self.stu_list:
            if stu_info["stu_name"] == name:
                exist = True
                self.stu_list.remove(stu_info)
                print("删除成功！")
        if exist == False:
            print("{}学生信息不存在".format(name))

    #定义运行的主函数
    def run(self):
        while True:
            #调用显示信息函数，函数必须要通过调用才能运行
            input_num = self.print_info()
            #程序只会判断1~6，输入其他字符应该进行提示，程序采用6个if语句，建议用1条if语句执行
            if input_num == "1":
                print("执行添加操作")
                self.add_stu_info()
            elif input_num == "2":
                print("执行删除操作")
                name = input("请输入要删除的学生姓名：")
                self.del_stu_info(name)
            elif input_num == "3":
                print("执行修改操作")
                name = input("请输入要修改的学生姓名：")
                self.modify_stu_info(name)
            elif input_num == "4":
                print("执行查询操作")
                name = input("请输入要查询的学生姓名：")
                self.get_single_info(name)
            elif input_num == "5":
                print("执行浏览操作")
                self.get_stu_info()
            elif input_num == "6":
                break
            else:
                print("字符输入错误，请按提示输入！")
    #调用主函数执行操作。采用if__name__="__main__":写法，表示此处如果是外部文件调用，不执行此处代码。__name__是指示当前py文件调用方式的方法。如果它等于"__main__"就表示直接执行，如果不是，则用来被别的文件调用，这个时候if就为False，就不执行外层的代码。
if __name__ == "__main__":
    #类的方法是需要通过对象执行的，类需要实例化为对象，通过对象调用相关方法（不包括类的静态方法）进行操作
    #实例化对象：对象=类()
    stuInfo = stuInfoSystem()
    #通过对象stuInfo调用类的run()方法
stuInfo.run()