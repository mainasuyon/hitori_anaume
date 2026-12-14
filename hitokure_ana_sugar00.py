### 入力:pencilboxファイル。（空白あり）
### 出力:minisatに入力するcnfファイル。
###      minisatからの出力を hitokure_ana_minisat_re00.awk で処理して、以下の結果を得ることを目的とする
###      pencilboxファイル。（以下の条件で、すべて数字を埋めたもの）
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

### 問題ファイル読み込み(pencilbox形式)
ymax = int(inputline[0])
xmax = int(inputline[1])
aaa = [[0 for i in range(xmax)] for j in range(ymax)]
for p in range(2,ymax+2):
    tmpline = inputline[p].split()
    j = p - 2
    for i in range(0,xmax):
        if tmpline[i] == ".":
            aaa[j][i] = 0 ### 空白マスは 0 。
        else:
            aaa[j][i] = int(tmpline[i]) ### 数字が確定しているマスはそのまま。

for j in range(0,ymax):
    for i in range(0,xmax):
        print(f"( int x_{j:02d}_{i:02d} 1 {xmax} )")

for j in range(0,ymax):
    for ia in range(0,xmax):
        for ib in range(ia+1,xmax):
            if aaa[j][ia] > 0 and aaa[j][ib] > 0 and aaa[j][ia] == aaa[j][ib] :
                print(f"( = x_{j:02d}_{ia:02d} x_{j:02d}_{ib:02d} ) ")
            else :
                print(f"( != x_{j:02d}_{ia:02d} x_{j:02d}_{ib:02d} ) ")

for ja in range(0,ymax):
    for jb in range(ja+1,ymax):
        for i in range(0,xmax):
            if aaa[ja][i] > 0 and aaa[jb][i] > 0 and aaa[ja][i] == aaa[jb][i] :
                print(f"( = x_{ja:02d}_{i:02d} x_{jb:02d}_{i:02d} ) ")
            else :
                print(f"( != x_{ja:02d}_{i:02d} x_{jb:02d}_{i:02d} ) ")
