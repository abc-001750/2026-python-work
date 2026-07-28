# ============================================
# Day 4 练习一：购物清单管理器
# ============================================
# 要求：
# 1. 程序开始时有一个空购物清单
# 2. 循环显示菜单：1.添加商品  2.删除商品  3.查看清单  4.退出
# 3. 选 1：输入商品名，添加到列表
# 4. 选 2：输入商品名，从列表删除（不存在要提示）
# 5. 选 3：打印所有商品（带序号）
# 6. 选 4：退出程序
# 7. 其他输入：提示"无效选项"
#
# 提示：
# - 用 while True 做主循环
# - 删除时先判断 if 商品 in 清单 再 remove()
# - 查看时用 for i, item in enumerate(清单, 1) 带序号
# ============================================

# 在下面写你的代码
l = []
print('开始程序')
while True:
    print('1.添加商品  2.删除商品  3.查看清单  4.退出')
    a = input('请输入选项:')
    if a == '1':
        new_name = input('请输入添加的商品名:')
        l.append(new_name)
        print('添加成功')
    elif a == '2':
        remove_name = input('请输入删除商品名:')
        if remove_name in l:
            l.remove(remove_name)
            print('删除成功')
        else:
            print('您输入的商品不存在列表中')
    elif a == '3':
        if len(l) ==0:
            print('商品列表为空')
        else:
            for i,item in enumerate(l,1):
                print(f'({i}):{item}')
    elif a == '4':
        break
    else:
        print('无效选项')        
print('退出程序')       
