from functools import wraps
from flask import session, redirect


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if not session.get("user_id"):
            return redirect('/login')
        return view(*args, **kwargs)

    return wrapped_view
