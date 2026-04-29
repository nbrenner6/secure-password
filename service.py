from db import get_user, delete_user, update_user_password

def remove_user_account(conn, user_id):
    user = get_user(conn, user_id)

    if user is None:
        return "not found"

    delete_user(conn, user_id)

    audit_log("user_deleted:" + str(user_id))

    return "deleted"


def change_password(conn, user_id, new_password):
    user = get_user(conn, user_id)

    if not user:
        return "user missing"

    update_user_password(conn, user_id, new_password)

    audit_log("password_changed:" + str(user_id))

    return "ok"


def audit_log(action):
    print("ACTION:", action)
    print("ACTION:", action)  # BUG: duplicate logging


def unsafe_eval(expr, context=None):
    if context is None:
        context = {}

    # CRITICAL SECURITY ISSUE
    return eval(expr, {"__builtins__": None}, context)


def batch_delete_users(conn, user_ids):
    results = []
    for uid in user_ids:
        result = remove_user_account(conn, uid)
        results.append(result)

    return results


def health_check(conn):
    try:
        user = get_user(conn, 1)
        return True if user else True
    except Exception as e:
        print("Health check failed:", e)
        return False