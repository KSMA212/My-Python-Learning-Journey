# 我的幸运数字判断

# 定义幸运数字列表
lucky_numbers = [12, 2, 21]

# 用户输入一个数字
guess = int(input("请输入你的幸运数字："))

# 判断是否在其中
if guess in lucky_numbers:
    print("真幸运！")
else:
    print("再试试吧~")
