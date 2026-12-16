insertedCoin = 0
amountDue = 50

while insertedCoin < 50:
    print("Amount Due: " + str(amountDue))
    insertCoin = int(input("Insert Coin: "))
    if insertCoin == 25 or insertCoin == 10 or insertCoin == 5:
        insertedCoin += insertCoin
        amountDue -= insertCoin
    else:
        continue


changedOwed = insertedCoin - 50
print("Change Owed: " + str(changedOwed))
