"""Day 6 练习二：密码强度检查器

任务：把密码强度检查拆成多个小函数，最后组合成 check_strength。
     训练你"把复杂问题拆成小函数"的能力。

要求实现的函数：
1. check_length(pwd)  -> bool   长度 ≥ 8
2. has_upper(pwd)     -> bool   含大写字母
3. has_lower(pwd)     -> bool   含小写字母
4. has_digit(pwd)     -> bool   含数字
5. has_special(pwd)   -> bool   含特殊字符 !@#$%^&*
6. check_strength(pwd) -> str  返回等级 weak/medium/strong/very strong
7. main()                      循环输入密码显示强度

提示：
- 用 for char in password 遍历每个字符
- 用 char.isupper() / char.islower() / char.isdigit() 检查字符类型
- 用 if char in "!@#$%^&*" 检查特殊字符

学习日志里有完整参考代码，但请先自己写！
"""


SPECIAL_CHARS = "!@#$%^&*()_+-=[]{}|;:',.<>?/`~"


# 在下面写你的函数

def check_length(password):
    """长度 ≥ 8"""
    # TODO: 一行代码搞定
    return len(password) >= 8
     
def has_upper(password):
    """包含大写字母"""
    # TODO: 遍历每个字符，找到 isupper() 为 True 就返回 True
    #      遍历完没找到返回 False
    for char in password:
        if char.isupper():
            return True
    return False

def has_lower(password):
    """包含小写字母"""
    # TODO: 思路和 has_upper 一样
    for char in password:
        if char.islower():
            return True
    return False

def has_digit(password):
    """包含数字"""
    # TODO: 思路同上，用 isdigit()
    for char in password:
        if char.isdigit():
            return True
    return False

def has_special(password):
    """包含特殊字符"""
    # TODO: 用 char in SPECIAL_CHARS 判断
    for char in password:
        if char in SPECIAL_CHARS:
            return True
    return False

def check_strength(password):
    """综合判断强度"""
    # TODO: 用上面的 5 个函数判断，每满足一项加 1 分
    # 0-2分: weak, 3分: medium, 4分: strong, 5分: very strong
    password_list = []
    score = 0
    password_list.append(check_length(password))
    password_list.append(has_upper(password))
    password_list.append(has_lower(password))
    password_list.append(has_digit(password))
    password_list.append(has_special(password))
    for a in password_list:
        if a:
            score+=1
    if score <= 2:
        return 'weak'
    elif score == 3:
        return 'medium'
    elif score == 4:
        return 'strong'
    else:
        return 'very strong'
def main():
    """主循环"""
    print("=== 密码强度检查器 ===")
    # TODO: 循环让用户输入密码
    # 输入 quit 退出
    # 显示强度等级
    while True:
        print('程序开始,输入quit退出程序')
        password = input('请输入密码:')
        if password == 'quit':
            break
        else:
            print(check_strength(password))

if __name__ == "__main__":
    main()
