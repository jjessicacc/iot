import sys  #sysモジュールをインポート

#while文で無限ループ
while True :
    try :
        print('ABC')
    except KeyboardInterrupt: #Ctrl+Cキーが押された
        print('終了')
        sys.exit()            #プログラムを強制的に終了
