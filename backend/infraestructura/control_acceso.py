# infraestructura/control_acceso.py
#
# Componente: ControlAcceso
# Capa: Infraestructura
# Responsabilidad: Gestiona autenticación, roles y permisos granulares;
#                  controla qué actor puede ver qué información.
# Usado por: Todos los componentes internos del sistema.


class ControlAcceso:
    """
    Gestiona autenticación, roles y permisos granulares.
    Es el guardián transversal del sistema: ningún componente
    entrega información sensible sin pasar por esta clase.

    Roles soportados:
        - 'estudiante'
        - 'docente'
        - 'docente_tutor'
        - 'registro_academico'
        - 'vicerrectoria'
        - 'sistemas'
    """

    def __init__(self):
        # Repositorio de sesiones activas: {token: {usuario_id, rol, sede}}
        self._sesiones_activas = {}

    def autenticar(self, usuario_id: str, contrasena: str) -> dict:
        """
        Autentica un usuario con sus credenciales institucionales.

        Parámetros:
            usuario_id: Código institucional del usuario (ej. código estudiantil o docente).
            contrasena: Contraseña del usuario.

        Retorna:
            dict con {token, rol, nombre, sede} si la autenticación es exitosa.
            dict con {error} si las credenciales son inválidas.

        Lógica pendiente:
            - Consultar BD de usuarios en capa de datos.
            - Generar token JWT firmado con clave interna.
            - Registrar el evento de acceso en la auditoría.
        """
        raise NotImplementedError("Por implementar: autenticar")

    def verificar_permiso(self, token: str, recurso: str, accion: str) -> bool:
        """
        Verifica si el portador del token tiene permiso para realizar
        una acción sobre un recurso específico.

        Parámetros:
            token:   Token de sesión activa del usuario.
            recurso: Nombre del recurso (ej. 'calificaciones', 'historial_tutor').
            accion:  Acción solicitada (ej. 'leer', 'escribir', 'generar').

        Retorna:
            True si el permiso existe para el rol del usuario, False en caso contrario.

        Lógica pendiente:
            - Decodificar y validar el token.
            - Buscar la matriz de permisos rol × recurso × acción.
            - Registrar el intento de acceso en auditoría (exitoso o denegado).
        """
        raise NotImplementedError("Por implementar: verificar_permiso")

    def cerrar_sesion(self, token: str) -> bool:
        """
        Invalida el token de sesión del usuario.

        Parámetros:
            token: Token de sesión a invalidar.

        Retorna:
            True si la sesión existía y fue cerrada, False si el token no existía.

        Lógica pendiente:
            - Eliminar el token del registro de sesiones activas.
            - Registrar el cierre de sesión en auditoría.
        """
        raise NotImplementedError("Por implementar: cerrar_sesion")

    def obtener_rol(self, token: str) -> str:
        """
        Retorna el rol del usuario asociado al token.

        Parámetros:
            token: Token de sesión activa.

        Retorna:
            String con el nombre del rol (ej. 'docente_tutor').
            None si el token no es válido o expiró.

        Lógica pendiente:
            - Decodificar el token y extraer el claim de rol.
            - Verificar que el token no haya expirado.
        """
        raise NotImplementedError("Por implementar: obtener_rol")
