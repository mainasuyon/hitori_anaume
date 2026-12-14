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
### 2013年に書いたスクリプトに、2026年にこの説明を追加しました

BEGIN{
 size = 8;
 ROW = 0;
}

{
 if(NR==1){
  size = $1;
 }else if((NR>2)&&(NR<size+3)){
  for(i=1;i<NF+1;i++){
   puz[(NR-3)*size+i-1] = $i;
  }
 }else if(NR!=2){
  print > "ans.txt";
 }
}

END{
 for(i=0;i<size*size;i++){
  for(j=0;j<size;j++){
   BUF[ROW] = BUF[ROW] i*size + j + 1 " ";
  }
  BUF[ROW] = BUF[ROW] "0"
  ROW = ROW+1;
 }

 for(i=0;i<size;i++){
  for(j=0;j<size;j++){
  for(k=0;k<size;k++){
    for(l=k+1;l<size;l++){
     BUF[ROW] = "-" ((i*size+j)*size+k+1) " -" ((i*size+j)*size+l+1)" 0";
     ROW = ROW+1;
    }
   }
  }
 }
 
 
#ヨコ方向に見て重複数字を決定
 for(i=0;i<size;i++){
  for(r=0;r<size;r++){
   b[r]=0; # 重複しない数字
  }
  for(k=1;k<size+1;k++){
  #各々の数字を見る
   c = 0; 
  #数字出現数カウンタ
   for(j=0;j<size;j++){
    if(puz[i*size+j] == k){
     c = c + 1 ;
    }
   }
   if(c>1){ #一回以上重複の場合
    first = 0 ; #初回は異なるように
    for(j=0;j<size;j++){
     if(puz[i*size+j]==k){
      if(first == 0){
       first = j+1;
      }else{
       b[j] = 1;
       for(l=0;l<size;l++){
        BUF[ROW] = BUF[ROW] -1*((i*size+(first-1))*size + l + 1) " ";
        BUF[ROW] = BUF[ROW] (i*size+j)*size + l + 1 " 0";
        ROW = ROW+1;        
       }
      }
     }
    }
   }
  }
  #この段階で b[*]==0の数字は全部異なっていること
  for(m=0;m<size-1;m++){
   first = 0;
   for(n=m;n<size;n++){
    if(b[n]==0){
     if(first == 0){
      first = n+1;
     }else{
      for(l=0;l<size;l++){
       BUF[ROW] = sprintf("%d %d 0",-1*((i*size+(first-1))*size + l + 1),-1*((i*size+n)*size + l + 1) );
       ROW = ROW+1;
      }
     }
    }
   } 
  }
 }
 
 #タテ方向に見て重複数字を決定
 for(i=0;i<size;i++){
  for(r=0;r<size;r++){
   b[r]=0; # 重複しない数字
  }
  for(k=1;k<size+1;k++){
  #各々の数字を見る
   c = 0; 
  #数字出現数カウンタ
   for(j=0;j<size;j++){
    if(puz[j*size+i] == k){
     c = c + 1 ;
    }
   }
   if(c>1){ #一回以上重複の場合
    first = 0 ; #初回は異なるように
    for(j=0;j<size;j++){
     if(puz[j*size+i]==k){
      if(first == 0){
       first = j+1;
      }else{
       b[j] = 1;
       for(l=0;l<size;l++){
        BUF[ROW] = BUF[ROW]  -1*((i+size*(first-1))*size + l + 1) " ";
        BUF[ROW] = BUF[ROW]  (i+size*j)*size + l + 1 " 0";
        ROW = ROW + 1;
       }
      }
     }
    }
   }
  }
  #この段階で b[*]==0の数字は全部異なっていること
  for(m=0;m<size-1;m++){
   first = 0;
   for(n=m;n<size;n++){
    if(b[n]==0){
     if(first == 0){
      first = n+1;
     }else{
      for(l=0;l<size;l++){
       BUF[ROW] = sprintf("%d %d 0",-1*((i+size*(first-1))*size + l + 1) , -1*((i+size*n)*size + l + 1) );
       ROW = ROW + 1;
      }
     }
    }
   } 
  }
 }
 printf "p cnf " size*size*size " " ROW "\n"
 for(p=0;p<ROW;p++){
  print BUF[p];
 }
}    






# for(i=0;i<size*size;i++){
#  if(i%size==0){
#   printf "\n";
#  }
#  printf puz[i] " ";
# }
#}