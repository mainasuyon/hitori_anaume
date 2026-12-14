【公開URL】
https://mainasuyon.github.io/hitori_anaume/

【目的】
パズル雑誌「パズル通信ニコリ」に掲載されているパズル「ひとりにしてくれ」の原稿作成補助を目的とします。
ファイル入出力については、業界標準ソフトのひとつ、「PencilBox」形式を想定しています。

【経緯】
「ひとりにしてくれ」パズルでは、以下の例のように、パズルを成立させるための骨組みと、投稿形式が異なります。
投稿形式では、（パズルの骨組みに影響を与えない範囲で）すべての項目を数値で埋めておくことが要求されます。

［骨組み］
1 0 0 0 3 0
1 2 0 2 3 0
1 0 5 0 3 0
0 4 0 0 0 4
0 0 5 0 0 0
3 5 0 3 5 0
［投稿形式］
6 5 4 3 2 1
6 4 5 4 2 3
6 1 3 5 2 4
5 2 1 6 4 2
4 6 3 2 1 5
1 3 2 1 3 6

変換の条件は以下です。
任意に２マスを選んで、その２マスが同じタテ列にあるか、あるいは同じヨコ列にある場合
1. いずれかのマスが空白マスであれば、その２マスに入る数字は異なる
2. 両方のマスがいずれも空白でなければ、その数字どうしが等しいか異なるかの関係性がそのまま保たれる

この変換について、2010年に、Sugar制約ソルバーを用いて解決しました。
hitokure_ana_sugar00.awk

また、Sugar制約ソルバーは環境構築負荷が大きいため、2011年にminisatのみを使用して変換するツールを作成しました。
minisatに入力するcnfファイルを直接生成するものです。
hitokure_ana_minisat00.awk
hitokure_ana_minisat_re00.awk

2026年に、以上の変換を、CP-SAT(python使用)に移植しました。
hitokure_ana_cpsat00.py
hitokure_ana_cpsat01.py
［入出力サンプル］
hitokure_ana_inputsample.txt
hitokure_ana_outputsample.txt
[実行例] python hitokure_ana_cpsat00.py hitokure_ana_inputsample.txt > hitokure_ana_outputsample.txt

また、以下は、Sugar版、minisat版のawkスクリプトのpython移植版です
hitokure_ana_sugar00.py
hitokure_ana_sugar00_re00.py
hitokure_ana_cnfgen00.py

ファイル名のhitokureは、「ひとりにしてくれ」の通称です。


また、「ひとりにしてくれ」の投稿形式変換について、web上で手軽に実行できる環境を作成しました。
index.html
Sugar、minisat、Python、CP-SATなどを導入しなくとも、ブラウザのみで変換が完結します。
また、ブラウザ内で処理は完結し、入力は外部へ送信されません。
minisolvers.jsの導入も検討しましたが、生成AI出力による簡易ソルバーで能力が足りると判断したため、実装はそちらになっています。
実行速度(Chrome、Ryzen 3 5300U。詳細は web版実行速度実測.txt)
  8x8   : 内蔵 2～17 ms / JSMiniSolvers 7～37 ms
  17x17 : 内蔵 26～56 ms / JSMiniSolvers 135～169 ms (いずれも0.2秒以内)
  平均で、内蔵の方が約3.6～4.1倍速い。
この差については呼び出し負荷などが予想されますが、今回は深入りしていません。
測定には比較用ページを使用しました。実験結果詳細は web版実行速度実測.txt をご覧ください。

以上のファイルはすべて、MIT LICENSE (著作権者:mainasuyon)で提供されます。

