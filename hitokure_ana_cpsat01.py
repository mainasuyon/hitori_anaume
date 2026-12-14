### 入力:pencilboxファイル。（空白あり）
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
from ortools.sat.python import cp_model

### 引数として入力ファイルを指定
argvv = sys.argv
with open(argvv[1]) as f:
    inputline = f.readlines()

### 問題ファイル読み込み(pencilbox形式)
ymax = int(inputline[0])
xmax = int(inputline[1])
aaa = [[0 for i in range(xmax)] for j in range(ymax)]
x   = [[0 for i in range(xmax)] for j in range(ymax)]
for p in range(2,ymax+2):
    tmpline = inputline[p].split()
    j = p - 2
    for i in range(0,xmax):
        if tmpline[i] == ".":
            aaa[j][i] = 0 ### 空白マスは 0 。
        else:
            aaa[j][i] = int(tmpline[i]) ### 数字が確定しているマスはそのまま。

m = cp_model.CpModel()

for j in range(0,ymax):
    for i in range(0,xmax):
        x[j][i] = m.NewIntVar(1, xmax, f"x{j}_{i}")

def line(cells, gs):
    reps, first = [], {}
    for c, g in zip(cells, gs):       ### zip() :cells,gsから同じ位置の要素を取り出し、c,gに納める
                                      ### cellsが制約変数列で、gsが入力数値列
        if g and g in first:          ### 入力盤面において０ではなく、また、その左側（左側確定？）に同じ数字がある
            m.Add(c == first[g])      # 確定済みで同じ数字は等しい ### firstに格納されているのは制約変数である
        else:
            if g: first[g] = c        ### 入力盤面において０ではない。上の条件から、初めて出現する数である。つまりcはgの代表元である
            reps.append(c)            # 代表マスと空白マスは全部異なる ### ０かどうかは関係ない
    m.AddAllDifferent(reps)

for j in range(ymax):
    line(x[j], aaa[j])
for i in range(xmax):
    line([x[j][i] for j in range(ymax)], [aaa[j][i] for j in range(ymax)])


s = cp_model.CpSolver()
if s.Solve(m) in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print(ymax)
    print(xmax)
    for j in range(0,ymax):
        for i in range(0,xmax):
            print(f"{str(s.Value(x[j][i]))} ",end='')
        print('')
else:
    sys.exit("UNSAT")
