
# オブジェクトの属性を参照
print('python'.upper)   # <built-in method upper of str object at 0x0000028730D4B8A0>

# upperメソッドの呼び出し
print('python'.upper()) # 'PYTHON'

# type関数の例：オブジェクトの型を調べる
type(1)     # <class 'int'>

# id関数の例：オブジェクトの識別値を得る
id(1)       # 140725660919056

# 変数
a=1
print(a)

b = a = 2
print(a)
print(b)

# 変数の開放
del a
# print(a) -> 変数開放しているので新たに代入が必要

# 変数名の先頭に数字はNG
x3=3
print(x3)

# キーワードの一覧
import keyword
print(keyword.kwlist)

# ライブラリ -> 本来はファイルの冒頭にまとめる
import math
res = math.sqrt(2)
print(res)

# asキーワード使用例
import random as r
res = r.randint(0,10)
print(res)

# モジュール内の特定オブジェクトのみ使用
from math import pi, cos
res = cos(pi)
print(res)
