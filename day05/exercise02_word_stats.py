# ============================================
# Day 5 练习二：字符统计器
# ============================================
# 要求：
# 1. 让用户输入一段文字
# 2. 统计每个字符出现的次数（用字典）
# 3. 按出现次数从多到少排序输出
# 4. 输出总字符数和不同字符数
#
# 提示：
# - 遍历字符串的每个字符
# - 用字典记录次数：char_count[char] = char_count.get(char, 0) + 1
# - 排序用 sorted(char_count.items(), key=lambda x: x[1], reverse=True)
#   （lambda 你可能还没学，照着抄就行，Day 6+ 会讲）
#
# 预期效果：
# 输入: hello world
# 输出:
#   l: 3次
#   o: 2次
#   h: 1次
#   e: 1次
#   (空格): 1次
#   w: 1次
#   r: 1次
#   d: 1次
#   总字符数: 11
#   不同字符数: 8
# ============================================

# 在下面写你的代码
# 1. 获取用户输入文字
text = input("请输入一段文字：")

# 2. 字典统计每个字符出现次数
char_count = {}
for char in text:
    # 不存在则默认0，次数+1
    char_count[char] = char_count.get(char, 0) + 1

# 3. 按出现次数降序排序，得到列表
sorted_list = sorted(char_count.items(), key=lambda x: x[1], reverse=True)

# 4. 循环打印每个字符和次数
for k, v in sorted_list:
    if k == " ":
        print(f"(空格): {v}次")
    else:
        print(f"{k}: {v}次")

# 5. 计算总字符、不重复字符数量
total_len = len(text)
diff_char = len(char_count)
print(f"总字符数: {total_len}")
print(f"不同字符数: {diff_char}")
