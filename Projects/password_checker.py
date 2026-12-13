# ask the user for a password with a input()
# check four things:
#    - the length is atleast 8 characters
#    - it has atleast one number
#    - it has atleast one uppercase letter
#    - it has atleast one symbol(anything that's not a letter or a number, like @, #,or !)
# print which checks passed and which failed, for example length: OK or number: missing
# at the end, print Strong password if all passsed, otherwise weak password


def check_password(password):

  has_number = False
  has_upper = False
  has_symbol = False

  result = {}

  if len(password) >= 8:
        result["length"] = "OK"
  else:
         result["length"] = "Failed"

  for ch in password:
    if ch.isdigit():
        has_number = True

    if ch.isupper():
        has_upper = True

    if not ch.isalnum():
        has_symbol = True


  result["number"] = "OK" if has_number else "Failed" 
  result["uppercase"] = "OK" if has_upper else "Failed"
  result["symbol"] = "OK" if has_symbol else "Failed"


  for check, status in result.items():
     print(f"{check}: {status}")

  if "Failed" not in result.values():
     return True
  else:
     return False

password = input("Enter your password: ")

if check_password(password):
    print("Strong password")
else:
    print("Weak password")

