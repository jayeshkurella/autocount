

def check_access(user,name):
    access =  user.user_access.all()
    if access:

        if getattr(access[0],name):
            return True
    return False