### 入力:minisatからの出力テキスト
### 出力:pencilboxファイル。（以下の条件で、すべて数字を埋めたもの）
###          任意に２マスを選んで、その２マスが同じタテ列にあるか、あるいは同じヨコ列にある場合
###          1. いずれかのマスが空白マスであれば、その２マスに入る数字は異なる
###          2. 両方のマスがいずれも空白でなければ、その数字どうしが等しいか異なるかの関係性がそのまま保たれる
###
### 暗黙の仮定(現在認識しているもの)
###  1. タテ列のサイズとヨコ列のサイズは等しい。つまり盤面は正方形である。
###  2. サイズは自然数値、というか、8 or 12 or 17 を想定
###

import sys

### 引数として入力ファイルを指定
argvv = sys.argv
with open(argvv[1]) as f:
    inputline = f.readlines()

bsize = int((len(inputline) - 2) ** (1/2))

#print(bsize)

aaa = {}

### sugar出力読み込み
for p in range(1,len(inputline)):
    tmparr = inputline[p].split()
    if len(tmparr) == 3 :
#        print(f"{tmparr[1]} {tmparr[2]}")
        aaa[tmparr[1]] = tmparr[2]

print(bsize)
print(bsize)
for j in range(0,bsize):
    for i in range(0,bsize):
        tmpstr = f"x_{j:02d}_{i:02d}"
        print(aaa[tmpstr],end = ' ')
    print('')