"""Day 6 练习一：函数化重构成绩管理系统

任务：把 Day 5 的成绩管理系统用函数重新组织一遍。
     每个功能做成一个独立函数，主菜单负责调用。

要求实现的函数：
1. input_student()        -> dict   录入一个学生
2. calculate_total(s)     -> int    计算单个学生总分
3. calculate_average(s)   -> float  计算单个学生平均分
4. show_all_students(lst) -> None   打印所有学生信息
5. find_student(lst, name) -> dict/None  按姓名查找
6. main()                          主菜单循环

学习日志里有完整参考代码，但请先自己写！
写不出来再看，看完关掉重新写一遍。
"""

# 在下面写你的函数

def display_width(s):
    """计算字符串在终端里的显示宽度：中文=2，英文/数字=1"""
    return sum(2 if ord(c) > 127 else 1 for c in str(s))


def pad(s, width, align='right'):
    """按显示宽度填充/截断字符串"""
    s = str(s)
    need = width - display_width(s)
    if need < 0:
        s = s[:width]
        need = 0
    if align == 'left':
        return s + ' ' * need
    if align == 'right':
        return ' ' * need + s
    left = need // 2
    return ' ' * left + s + ' ' * (need - left)


def input_student():
    """录入一个学生，返回学生字典"""
    name = input('请输入学生姓名:')
    chinese = int(input('请输入语文成绩:'))
    math = int(input('请输入数学成绩:'))
    english = int(input('请输入英语成绩:'))
    return {'name':name,'chinese':chinese,'math':math,'english':english}


def calculate_total(student):
    """计算单个学生总分"""
    return student['chinese']+student['math']+student['english']


def calculate_average(student):
    """计算单个学生平均分"""
    return float(calculate_total(student)/3)


def show_all_students(students):
    """显示所有学生信息"""
    if not students:
        print("暂无学生数据")
        return

    headers = ['姓名', '语文', '数学', '英语', '总分', '平均']
    rows = []
    for s in students:
        total = calculate_total(s)
        avg = calculate_average(s)
        rows.append([s['name'], s['chinese'], s['math'], s['english'], total, f"{avg:.1f}"])

    # 1. 算每列需要多宽（按显示宽度）
    col_widths = []
    for i in range(len(headers)):
        max_w = display_width(headers[i])
        for row in rows:
            max_w = max(max_w, display_width(row[i]))
        col_widths.append(max_w)

    # 2. 画横线：+---+---+...+
    def hline(char='-'):
        parts = ['']
        for w in col_widths:
            parts.append(char * (w + 2))
        return '+' + '+'.join(parts[1:]) + '+'

    # 3. 画一行数据
    def draw_row(cells, align='right'):
        padded = [pad(c, w, align) for c, w in zip(cells, col_widths)]
        return '| ' + ' | '.join(padded) + ' |'

    print(hline('-'))
    print(draw_row(headers, 'center'))
    print(hline('='))
    for row in rows:
        print(draw_row(row, 'right'))
        print(hline('-'))

def find_student(students, name):
    """按姓名查找学生，找到返回字典，找不到返回 None"""
    for student in students:
        if student['name'] == name:
            return student
    return None    

def main():
    """主菜单循环"""
    students = [{"name": "张三", "chinese": 90, "math": 85, "english": 95},
        {"name": "李四", "chinese": 88, "math": 92, "english": 80}]
    # TODO: 写一个循环菜单
    # 选项：1.添加学生 2.显示所有 3.查找 4.退出
    while True:
        print("\n=== 学生成绩管理系统 V2 ===")
        print("1. 添加学生")
        print("2. 显示所有学生")
        print("3. 查找学生")
        print("4. 退出")
        a = input('请输入选项:')
        if a =='1':
            s = input_student()
            students.append(s)
            print(f"已添加:{s['name']}")
        elif a =='2':
            show_all_students(students)
        elif a =='3':
            name = input('请输入学生姓名:')
            result = find_student(students, name)
            if result:
                print(f'找到了:{result}')
            else:
                print(f'没找到:{result}')
        elif a =='4':
            break
        else:
            print('选项非法,请重新输入')
if __name__ == "__main__":
    main()
