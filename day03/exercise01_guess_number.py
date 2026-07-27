# 练习一：猜数字游戏
# 要求：
# 1. 程序生成一个 1-100 的随机数
# 2. 让用户循环猜数字
# 3. 每次提示"太大了"或"太小了"或"猜对了"
# 4. 猜对后输出"恭喜！你猜了 X 次"，程序结束
#
# 提示：
# - 先在文件最上面写 import random
# - 用 random.randint(1, 100) 生成随机数
# - 用 while True 做无限循环，猜对了用 break 跳出
# - 用一个变量 count 记录猜了多少次
# - 用 Day 2 学的 if/elif/else 判断大小

# 在下面写你的代码：

import random
num = random.randint(1,100)
count = 0
print("猜数字游戏开始!数字范围1~100,猜对结束")
while True:
    x = int(input('请输入您本次猜的数字:'))
    count+=1
    if x == num:
        print(f'恭喜您,猜对了!,您一共猜了{count}次')
        break
    elif x>num:
        print('太大了,往小试试')
    else:
        print('太小了,往大试试')
