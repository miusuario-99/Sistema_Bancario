from rest_framework.permissions import BasePermission


class GruposPermitidosAPI(BasePermission):
    """
    Permite el acceso a superusuarios y a usuarios
    pertenecientes a los grupos autorizados.
    """

    def has_permission(self, request, view):

        user = request.user

        if not user or not user.is_authenticated:
            return False

        if user.is_superuser:
            return True

        grupos = getattr(view, "grupos_permitidos", [])

        return user.groups.filter(
            name__in=grupos
        ).exists()
