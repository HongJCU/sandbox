password_user = input("Please enter your password: ")
character_count = len(password_user)
while (character_count < 2):
    print("Password is too short")
    password_user = input("Please enter your password: ")

asterisk_string = "*" * len(password_user)
print(asterisk_string)

