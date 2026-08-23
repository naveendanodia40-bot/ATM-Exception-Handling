class InvalidBalanceError(Exception):
    pass
class InvalidAmountError(Exception):
    pass
class InvalidPinError(Exception):
    pass

balance =int(input("Enter balance:"))
Amount =int(input("Enter amount:"))
Pin =int(input("Enter pin:"))

if Pin == 1000:
    print("Login successful")
else:
    raise InvalidPinError("Invalid Pin")

if balance<0:
    raise InvalidBalanceError("balance negative nhi ho sakta")

if Amount>balance:
    raise InvalidAmountError("Invalid balance")
print("Remaining Withdrawal=", balance - Amount)







