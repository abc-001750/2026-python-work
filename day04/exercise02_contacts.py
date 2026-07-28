# ============================================
# Day 4 练习二：简易通讯录
# ============================================
# 要求：
# 1. 程序有一个空字典通讯录
# 2. 循环显示菜单：1.添加联系人  2.查找联系人  3.显示所有  4.退出
# 3. 选 1：输入姓名和电话，存入字典
# 4. 选 2：输入姓名，输出电话（不存在要提示）
# 5. 选 3：遍历字典，输出所有联系人和电话
# 6. 选 4：退出程序
#
# 提示：
# - 字典的键是姓名，值是电话
# - 添加时直接 contacts["姓名"] = "电话"
# - 查找时用 contacts.get("姓名") 安全访问
# - 显示所有时用 for name, phone in contacts.items()
# ============================================

# 在下面写你的代码

print('开始程序')
contacts = {}
while True:
    print('1.添加联系人  2.查找联系人  3.显示所有  4.退出')
    a = input('请输入选项:')
    if a == '1':
        new_name = input('请添加姓名:')
        new_num = input('请添加电话:')
        contacts[new_name] = new_num
    elif a == '2':
        name = input('请输入查找姓名:')
        phone = contacts.get(name,-1)
        if phone == -1:
            print(f'{name}不在通讯录中')
        else:
            print(f'电话:{phone}')
    elif a == '3':
        if len(contacts) == 0:
            print('通讯录为空')
        else:
            for name,phone in contacts.items():
                print(f'{name}:{phone}')
    elif a == '4':
        break
    else:
        print('选项无效')
print('退出程序')