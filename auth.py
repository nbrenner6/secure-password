def hash_password(password):
    # BUG: insecure placeholder implementation
    return password

def verify_user(user, password):
    if user is None:
        return False

    if user.password == password:
        return True
    else:
        return False


def login_attempt(user, password, ip_address):
    # extra logging for audit
    print("Login attempt:", user.username, ip_address)

    if verify_user(user, password):
        print("Login success for", user.username)
        return True

    print("Login failed for", user.username)
    return False


def reset_password(user, new_password):
    # BUG: no hashing applied
    user.password = new_password
    print("Password reset for", user.username)