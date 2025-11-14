password = input("Enter A Password:")
print(password)

errors=[]
if len(password)<8:
    errors.append("Password too short!")

if not any(p.isupper() for p in password):
    errors.append("No Uppercase Letter in Password!")

if not any(p.islower() for p in password):
    errors.append("No Lowercase Letter in Password!")

if not any(p.isdigit() for p in password):
    errors.append("No Digit in Password!")

if not any(p in "!@#$%^&*()-+=" for p in password):
    errors.append("No Uppercase Letter in Password")

if errors == []:
    print("Strong Password!")
else:
    print(errors)