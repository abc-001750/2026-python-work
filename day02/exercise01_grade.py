# 练习一：成绩等级判断
# 要求：
# 1. 让用户输入一个成绩（0-100 的整数）
# 2. 按以下规则输出等级：
#    90-100：A（优秀）
#    80-89：B（良好）
#    70-79：C（中等）
#    60-69：D（及格）
#    0-59：F（不及格）
# 3. 如果输入不在 0-100 范围内，输出"成绩无效"
#
# 提示：
# - 用 int() 把输入转成整数
# - 用 if/elif/else 结构
# - 先判断"无效"的情况（< 0 或 > 100）

# 在下面写你的代码：

score = int(input('请输入成绩:'))
if score<0 or score>100:
    print('成绩无效')
elif score>=90:
    print('A')
elif score>=80:
    print('B')
elif score>=70:
    print('C')
elif score>=60:
    print('D')
else:
    print('F')
