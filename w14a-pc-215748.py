def handle(user):
    if is_admin(user):
        audit(user)
        grant(user)
