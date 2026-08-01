# ============================================
# Day 5 综合项目：学生成绩管理系统
# ============================================
# 这是 Week 1 的毕业项目，用到 Day 1-4 的所有知识：
# - 变量、input/print、int() 类型转换
# - if/elif/else 条件判断
# - while True 循环 + break
# - 列表 append + 遍历
# - 字典 + 键值访问
# - 列表嵌套字典
#
# 功能菜单：
# 1. 添加学生（姓名 + 三科成绩）
# 2. 查看所有学生（含总分和平均分）
# 3. 查找学生（按姓名）
# 4. 统计成绩（各科平均、最高/最低分）
# 5. 退出
#
# 数据结构：
# students = [
#     {"name": "张三", "chinese": 90, "math": 85, "english": 78},
#     {"name": "李四", "chinese": 70, "math": 95, "english": 88},
# ]
#
# 自我挑战（做完基本功能后再加）：
# - 修改学生成绩
# - 删除学生
# - 按总分排序显示
# ============================================

# 在下面写你的代码

students = [
     {"name": "张三", "chinese": 90, "math": 85, "english": 78},
     {"name": "李四", "chinese": 70, "math": 95, "english": 88},
 ]
print('开始')
while True:
    print('功能菜单:1. 添加学生 2. 查看所有学生 3. 查找学生 4. 统计成绩 5. 修改学生成绩 6. 删除学生 7. 按总分排序显示 8. 退出')
    a = (input('请输入选项:'))
    if a == '1':
        new_name = input('请输入新添加的学生姓名:')
        n = True
        for student in students:
            if new_name == student['name']:
                print('该学生已经在系统中')
                n = False
                break
        while n:       
            new_chinese = int(input('请输入该学生语文成绩:'))
            new_math = int(input('请输入该学生数学成绩:'))
            new_english = int(input('请输入该学生英语成绩:'))
            students.append({"name":new_name,"chinese":new_chinese,"math":new_math,"english":new_english})
            print('添加成功！')
            print(f'姓名:{new_name},语文:{new_chinese},数学:{new_math},英语:{new_english}')
            n = False
    elif a == '2':
        if len(students) == 0:
            print('列表里没有学生')
        else:
            for student in students:
                all_score = int(student["chinese"]+student["math"]+student["english"])
                score = float(all_score/3)
                print(f"学生姓名:{student['name']},总分:{all_score},平均分:{score:.2f}")
    elif a == '3':
        t = True
        new_name = input('请输入查询的学生姓名:')
        for student in students:
            if new_name == student['name']:
                print(f"姓名:{student['name']},语文:{student['chinese']},数学:{student['math']},英语:{student['english']}")
                t = False
        while t:
            print('该学生不在系统中')
            t = False
    elif a == '4':
        #先统计列表里有无学生，若为空列表则使用下标时会报错
        if len(students) == 0:
            print('列表里面没有学生')
        else:
            all_chinese = 0
            all_math = 0
            all_english = 0
            lenth = len(students)
            max_chinese = students[0]['chinese']
            max_math = students[0]['math']
            max_english = students[0]['english']
            min_chinese = students[0]['chinese']
            min_math = students[0]['math']
            min_english = students[0]['english']
            for student in students:
                all_chinese += student['chinese']
                all_math += student['math']
                all_english += student['english']
                if student['chinese']>max_chinese:
                    max_chinese = student['chinese']
                if student['chinese']<min_chinese:
                    min_chinese = student['chinese']
                if student['math']>max_math:
                    max_math = student['math']
                if student['math']<min_math:
                    min_math = student['math']
                if student['english']>max_english:
                    max_english = student['english']
                if student['english']<min_english:
                    min_english = student['english']
            chinese = float(all_chinese/lenth)
            math = float(all_math/lenth)
            english = float(all_english/lenth)
            print(f'语文平均分:{chinese:.2f},数学平均分:{math:.2f},英语平均分；{english:.2f}')
            print(f'语文最高分:{max_chinese} 最低分：{min_chinese},数学最高分:{max_math} 最低分:{min_math},英语最高分{max_english} 最低分:{min_english}')
    elif a == '5':
        name = input('请输入需要修改成绩的学生姓名:')
        name_list = []
        for student in students:
            name_list.append(student['name'])
        if name in name_list:
                while True:
                    print('1.语文   2.数学  3.英语  4.退出')
                    b = (input('请输入需要修改的科目:'))
                    if b == '1':
                        new_chinese = int(input('请输入新的语文分数:'))
                        for student in students:
                            if name == student['name']:
                                student['chinese'] = new_chinese
                                print('修改成功!')
                    elif b == '2':
                        new_math = int(input('请输入新的数学分数:'))
                        for student in students:
                            if name == student['name']:
                                student['math'] = new_math
                                print('修改成功!')
                    elif b == '3':
                        new_english = int(input('请输入新的英语分数:'))
                        for student in students:
                            if name == student['name']:
                                student['english'] = new_english
                                print('修改成功!')
                    elif b == '4':
                        break
                    else:
                        print('选项非法!')
                print()
        else:
            print('列表里没有该学生')
    elif a == '6':
        name = input('请输入需要删除的学生姓名:')
        name_list = []
        for student in students:
            name_list.append(student['name'])
        if name in name_list:
            lenth = len(students)
            i = 0
            while i<lenth:
                if name == students[i]['name']:
                    students.pop(i)
                    break
                i+=1
            print('删除成功!')
        else:
            print('列表里没有该学生')
    elif a == '7':
        #先统计列表里有无学生，若为空列表则使用下标时会报错
        if len(students) == 0:
            print('列表里面没有学生')
        else:
            # 按总分从大到小排序，一步到位
            students.sort(key=lambda s: s["chinese"]+s["math"]+s["english"], reverse=True)
            print("已按总分降序完成排序！")
            # 顺带打印排序结果
            for stu in students:
                total = stu["chinese"]+stu["math"]+stu["english"]
                print(f"{stu['name']} 总分：{total}")
    elif a == '8':
        break
    else:
        print('选项非法,请重新输入!')
    print()
print('退出')   
