# presentacion/portal_estudiante.py
#
# Componente: PortalEstudiante (Portal web / PWA)
# Capa: Presentación
# Responsabilidad: Interfaz para estudiantes; funciona en móvil con soporte offline
#                  básico (consulta de materias y estado de matrícula).
# Usado por: Estudiante.
#
# DISEÑO UX: Interfaz optimizada para móvil con conexiones lentas.
#            Carga mínima de datos, caché agresivo, soporte offline para consultas.


from backend.negocio.gestor_matriculas import GestorMatriculas
from backend.negocio.gestor_calificaciones import GestorCalificaciones
from backend.negocio.motor_reglas_academicas import MotorReglasAcademicas
from backend.infraestructura.control_acceso import ControlAcceso
from backend.infraestructura.sincronizacion_offline import SincronizacionOffline


class PortalEstudiante:
    """
    Controlador de la interfaz del estudiante (PWA — Progressive Web App).

    Cada método representa un caso de uso que el estudiante puede iniciar
    desde su dispositivo móvil. Los métodos verifican autenticación antes
    de delegar a los componentes de negocio.

    El portal detecta el modo de conectividad y ajusta el comportamiento:
        - Online: opera normalmente contra el servidor.
        - Offline: sirve datos del caché local; encola acciones para sincronizar.

    Depende de: GestorMatriculas, GestorCalificaciones, MotorReglasAcademicas,
                ControlAcceso, SincronizacionOffline
    """

    def __init__(self, gestor_matriculas: GestorMatriculas,
                 gestor_calificaciones: GestorCalificaciones,
                 motor_reglas: MotorReglasAcademicas,
                 control_acceso: ControlAcceso,
                 sincronizacion: SincronizacionOffline):
        self._gestor_matriculas = gestor_matriculas
        self._gestor_calificaciones = gestor_calificaciones
        self._motor_reglas = motor_reglas
        self._control_acceso = control_acceso
        self._sincronizacion = sincronizacion

    def ver_materias_disponibles(self, token: str) -> dict:
        """
        Retorna las materias que el estudiante puede cursar en el semestre actual.
        Disponible también en modo offline (datos cacheados al último acceso online).

        Parámetros:
            token: Token de sesión del estudiante autenticado.

        Retorna:
            dict con {materias: list, semestre_activo, creditos_disponibles, modo_offline: bool}.

        Lógica pendiente:
            - Verificar el token con ControlAcceso.
            - Si hay conexión: consultar MotorReglasAcademicas y cachear el resultado.
            - Si no hay conexión: servir desde el caché local con indicador 'modo_offline: True'.
        """
        raise NotImplementedError("Por implementar: ver_materias_disponibles")

    def realizar_matricula(self, token: str, id_grupo: str) -> dict:
        """
        Matricula al estudiante en el grupo seleccionado.

        Parámetros:
            token:    Token de sesión del estudiante.
            id_grupo: Identificador del grupo en el que desea matricularse.

        Retorna:
            dict con {exito, mensaje, horario_actualizado}.

        Lógica pendiente:
            - Verificar token y permiso 'matriculas.escribir'.
            - Si está offline: informar que la matrícula requiere conexión (no se puede encolar
              porque depende de cupos en tiempo real).
            - Si está online: delegar a GestorMatriculas.matricular_estudiante().
        """
        raise NotImplementedError("Por implementar: realizar_matricula")

    def consultar_calificaciones(self, token: str, semestre: str = None) -> dict:
        """
        Retorna las calificaciones del estudiante.
        Disponible en modo offline con los últimos datos sincronizados.

        Parámetros:
            token:    Token de sesión del estudiante.
            semestre: Período a consultar. Si es None, retorna el período activo.

        Retorna:
            dict con {calificaciones: list, promedio_semestral, modo_offline: bool}.

        Lógica pendiente:
            - Verificar token.
            - Delegar a GestorCalificaciones.consultar_calificaciones_estudiante().
            - Cachear el resultado para disponibilidad offline.
        """
        raise NotImplementedError("Por implementar: consultar_calificaciones")

    def consultar_estado_matricula(self, token: str) -> dict:
        """
        Retorna el estado actual de la matrícula del estudiante.
        Disponible en modo offline (datos cacheados).

        Parámetros:
            token: Token de sesión del estudiante.

        Retorna:
            dict con {materias_matriculadas, horario, estado_pago, modo_offline: bool}.

        Lógica pendiente:
            - Verificar token.
            - Delegar a GestorMatriculas.consultar_estado_matricula().
            - Cachear para modo offline.
        """
        raise NotImplementedError("Por implementar: consultar_estado_matricula")

    def ver_plan_estudios(self, token: str) -> dict:
        """
        Retorna el plan de estudios del programa del estudiante con su avance.
        Ideal para visualización en móvil: datos ligeros, cacheables.

        Parámetros:
            token: Token de sesión del estudiante.

        Retorna:
            dict con {programa, plan_estudios: list, materias_aprobadas: list,
                      porcentaje_completado, modo_offline: bool}.

        Lógica pendiente:
            - Verificar token.
            - Obtener el plan de estudios desde MotorReglasAcademicas.
            - Cruzar con el historial del estudiante para marcar el avance.
            - Cachear agresivamente (el plan cambia rara vez).
        """
        raise NotImplementedError("Por implementar: ver_plan_estudios")
