def bank(balance,withdraw):
    if balance >= withdraw:
        rm = balance - withdraw
        print("withdraw successfully")
        print("Remaining amount=",rm)
    else:
        print("Insufficient balance.")

bank(5000 ,1000)