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
###

import sys

### 引数として入力ファイルを指定
argvv = sys.argv
with open(argvv[1]) as f:
	open(argvv[1])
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
			aaa[j][i] = 0 ### 空白マスは 0 .
		else:
			aaa[j][i] = int(tmpline[i]) ### 数字が確定しているマスはそのまま


### コメント
print("c DIMACS CNF form for hitokure anaume")

### 変数の数と節の数を出力。（現時点で確定ずみ）
print(f"p cnf {xmax*xmax*xmax} {xmax*xmax*xmax*(xmax-1)}" )

### 各マスに入る数値は、1 から xmax(=ymax) まで
for j in range(0,ymax):
	for i in range(0,xmax):
		for p in range(1,xmax+1):
			str = ''
			for q in range(1,xmax+1):
				if p == q :
					str = f"{str} {(j*xmax+i)*xmax+q} "
				else :
					str = f"{str} {-1*((j*xmax+i)*xmax+q)} "
			str = f"{str} 0"
			print(str)

### 同じヨコ列に入る２マスについて
for j in range(0,ymax):
	for ia in range(0,xmax):
		for ib in range(ia+1,xmax):
			if aaa[j][ia] == 0 or aaa[j][ib] == 0 :
				for p in range(1,xmax+1):
					print(f"{(j*xmax+ia)*xmax+p} {(-1)*((j*xmax+ib)*xmax+p)} 0")
			elif aaa[j][ia] == aaa[j][ib] :
				for p in range(1,xmax+1):
					print(f"{(j*xmax+ia)*xmax+p} {(j*xmax+ib)*xmax+p} 0")
			else :
				for p in range(1,xmax+1):
					print(f"{(j*xmax+ia)*xmax+p} {(-1)*((j*xmax+ib)*xmax+p)} 0")

### 同じタテ列に入る２マスについて
for ja in range(0,ymax):
	for jb in range(ja+1,ymax):
		for i in range(0,xmax):
			if aaa[ja][i] == 0 or aaa[ja][i] == 0 :
				for p in range(1,xmax+1):
					print(f"{(ja*xmax+i)*xmax+p} {(-1)*((jb*xmax+i)*xmax+p)} 0")
			elif aaa[ja][i] == aaa[jb][i] :
				for p in range(1,xmax+1):
					print(f"{(ja*xmax+i)*xmax+p} {(jb*xmax+i)*xmax+p} 0")
			else :
				for p in range(1,xmax+1):
					print(f"{(ja*xmax+i)*xmax+p} {(-1)*((jb*xmax+i)*xmax+p)} 0")
