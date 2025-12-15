consume = float(input())
if 0<= consume <= 60 :
    if 0 <= consume <= 30:
        amount = consume * 30 +400
    else:
        amount = 30 * 30 +(consume - 30) * 37 +550
    print(amount)
elif consume > 60:
    if 61<= consume <90:
        amount = consume * 42 + 650
    elif 91<= consume < 180:
        amount = 90 * 42 + (consume - 90)*50 + 1500
    else:
        amount = 90 * 42 + 90 * 50 + (consume - 180)*75 + 2000
    print(amount)