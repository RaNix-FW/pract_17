def is_password_good(password):
    more_than_8 = False
    have_uppercase = False
    have_lowercase = False
    have_number = False

    if len(password) > 8:
        more_than_8 = True

    for char in password:
        if 'A' <= char <= 'Z':
            have_uppercase = True
        elif 'a' <= char <= 'z':
            have_lowercase = True
        elif '0' <= char <= '9':
            have_number = True

    if more_than_8 == True and have_uppercase == True and have_lowercase == True and have_number == True:
        return True
    else:
        return False

print(is_password_good('aabbCC11OP'))
print(is_password_good('abC1pu'))
