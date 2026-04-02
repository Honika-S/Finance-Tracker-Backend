def check_permission(role, action):
    permissions = {
        "viewer": ["read"],
        "analyst": ["read", "filter"],
        "admin": ["read", "filter", "write", "delete"]
    }
    return action in permissions.get(role, [])