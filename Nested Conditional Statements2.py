has_keycard = True
security_level = 3

if has_keycard:
    if security_level >= 5:
        print("Access granted to the secret laboratory.")
    else:
        print("Access denied. Your security level is too low.")
else:
    print("Access denied. You do not have a keycard.")