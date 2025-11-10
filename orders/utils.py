from functools import wraps
from django.core.exceptions import PermissionDenied

def role_required(*allowed_roles):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            if not request.user.is_authenticated:
                from django.contrib.auth.views import redirect_to_login
                return redirect_to_login(next=request.get_full_path())
            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)
            if request.user.role not in allowed_roles:
                raise PermissionDenied("You do not have permission for this action.")
            return view_func(request, *args, **kwargs)
        return _wrapped
    return decorator
