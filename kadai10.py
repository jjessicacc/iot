#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# --- 課題で提供された初期変数 ---
menu = {1:'まぐろ', 2:'えび', 3:'いくら', 4:'とろ'}
price = {'まぐろ':300, 'えび':200, 'いくら':500, 'とろ':1000}

# --- ここから各自作成する部分 ---

# 1. 合計金額の初期化
total = 0

while True:
    # 2. メニューの表示
    print("*********メニュー********")
    for key in menu:
        # 品名を取得
        item_name = menu[key]
        # 価格を取得（品名をキーにしてprice辞書から検索）
        item_price = price[item_name]
        # 指定の形式で表示: "1:まぐろ:¥300"
        print(f"{key}:{item_name}:¥{item_price}")

    # 3. ユーザー入力の取得
    try:
       
        selection = int(input("メニュー--->"))
    except ValueError:
        
        print("番号が存在しません")
        print(f"###現在の料金:¥{total}-")
        continue

    # 4. 判定ロジック
    if selection == 9:
        # 9が入力された場合、ループを抜ける（注文終了）
        break
    
    elif selection in menu:
        # メニューにある番号(1~4)が入力された場合
        item_name = menu[selection]   
        add_price = price[item_name]  
        total += add_price            
    
    else:
        
        print("番号が存在しません")

    # 5. 現在の合計金額を表示
    print(f"###現在の料金:¥{total}-")


# --- 課題で提供された結び ---
print('お会計:¥%d円'% (total))

