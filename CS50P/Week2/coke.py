amountDue = 50
insertedCoin = 0

while insertedCoin < 50:
    print("Amount Due:", amountDue)
    insertCoin = int(input("Insert Coin: "))

    if insertCoin in [25,10,5]:
        insertedCoin += insertCoin
        amountDue -= insertCoin

changeOwed = insertedCoin - 50
print("Change Owed:", changeOwed)
