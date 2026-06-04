# presentacion/portal_docente.py
#
# Componente: PortalDocente
# Capa: Presentación
# Responsabilidad: Interfaz para registro de notas, listas de grupos, reporte de
#                  inasistencias, generación de actas y seguimiento de tutorados.
# Usado por: Docente, Docente tutor.
#
# DISEÑO UX CRÍTICO: Los docentes de mayor antigüedad tienen alta resistencia al cambio.
#                    La interfaz debe ser SIMPLE, sin curva de aprendizaje. No pueden
#                    asistir a capacitaciones fuera de horario laboral.
#                    Máxima prioridad: registro de notas en 3 clics o menos.


from backend.negocio.gestor_calificaciones import GestorCalificaciones
from datos.bd_academica import BDacademica
from backend.infraestructura.control_acceso import ControlAcceso


class PortalDocente:
    """
    Controlador de la interfaz del docente y del docente tutor.

    Diseñado para máxima simplicidad: el flujo principal (registrar nota) debe
    poder completarse sin leer manuales. La interfaz hereda el comportamiento
    familiar del sistema anterior donde sea posible.

    El docente tutor tiene acceso adicional al historial completo de sus tutorados,
    incluyendo datos sensibles, solo para los estudiantes que le fueron asignados.

    Depende de: GestorCalificaciones, BDacademica, ControlAcceso
    """

    def __init__(self, gestor_calificaciones: GestorCalificaciones,
                 bd_academica: BDacademica,
                 control_acceso: ControlAcceso):
        self._gestor_calificaciones = gestor_calificaciones
        self._bd = bd_academica
        self._control_acceso = control_acceso

    def ver_mis_grupos(self, token: str) -> list:
        """
        Retorna la lista de grupos asignados al docente en el semestre activo.
        Es la pantalla de inicio del portal docente.

        Parámetros:
            token: Token de sesión del docente.

        Retorna:
            Lista de dicts con {id_grupo, materia, horario, sede, total_estudiantes,
                                notas_pendientes, proxima_sesion}.

        Lógica pendiente:
            - Verificar token y rol 'docente'.
            - Consultar BDacademica los grupos asignados al docente en el período activo.
            - Destacar visualmente (en la respuesta) los grupos con notas pendientes.
        """
        raise NotImplementedError("Por implementar: ver_mis_grupos")

    def ver_listado_grupo(self, token: str, id_grupo: str) -> dict:
        """
        Retorna el listado de estudiantes de un grupo con su estado de calificación.

        Parámetros:
            token:    Token de sesión del docente.
            id_grupo: Identificador del grupo.

        Retorna:
            dict con {grupo, materia, estudiantes: list, notas_cerradas: bool}.

        Lógica pendiente:
            - Verificar token y que el docente sea el asignado al grupo.
            - Delegar a GestorCalificaciones.consultar_listado_grupo().
        """
        raise NotImplementedError("Por implementar: ver_listado_grupo")

    def registrar_nota_estudiante(self, token: str, id_grupo: str,
                                   id_estudiante: str, nota: float) -> dict:
        """
        Registra o actualiza la nota de un estudiante en el grupo.
        Operación más frecuente del portal; debe ser rápida y sin fricción.

        Parámetros:
            token:         Token del docente.
            id_grupo:      Grupo al que pertenece el estudiante.
            id_estudiante: Código del estudiante.
            nota:          Calificación (0.0 a 5.0).

        Retorna:
            dict con {exito, mensaje, confirmacion_visual}.

        Lógica pendiente:
            - Verificar token y permisos.
            - Extraer id_materia del grupo para delegar a GestorCalificaciones.registrar_nota().
            - Retornar confirmación inmediata para que el docente continúe con el siguiente.
        """
        raise NotImplementedError("Por implementar: registrar_nota_estudiante")

    def registrar_inasistencias_sesion(self, token: str, id_grupo: str,
                                        fecha: str,
                                        estudiantes_ausentes: list) -> dict:
        """
        Registra las inasistencias de una sesión de clase.

        Parámetros:
            token:               Token del docente.
            id_grupo:            Grupo de la sesión.
            fecha:               Fecha de la sesión (ISO 8601).
            estudiantes_ausentes: Lista de id_estudiante ausentes.

        Retorna:
            dict con {registradas, alertas_desercion: list}.

        Lógica pendiente:
            - Verificar token.
            - Delegar a GestorCalificaciones.reportar_inasistencia().
            - Si hay alertas de deserción: mostrarlas al docente con información básica.
        """
        raise NotImplementedError("Por implementar: registrar_inasistencias_sesion")

    def generar_acta_grupo(self, token: str, id_grupo: str) -> dict:
        """
        Genera el acta oficial de notas del grupo y la deja lista para descarga.

        Parámetros:
            token:    Token del docente.
            id_grupo: Identificador del grupo.

        Retorna:
            dict con {url_descarga, id_documento, advertencias}.

        Lógica pendiente:
            - Verificar token.
            - Verificar que no haya notas pendientes antes de generar.
            - Delegar a GestorCalificaciones.generar_acta_notas().
            - Retornar URL de descarga del PDF generado.
        """
        raise NotImplementedError("Por implementar: generar_acta_grupo")

    def ver_historial_tutorado(self, token: str, id_estudiante: str) -> dict:
        """
        Retorna el historial completo de un estudiante tutorado, incluyendo datos sensibles.
        Solo disponible para docentes con rol 'docente_tutor' asignados a ese estudiante.

        Parámetros:
            token:         Token del docente tutor.
            id_estudiante: Código del estudiante tutorado.

        Retorna:
            dict con {academico, inasistencias, alertas, bienestar_salud,
                      situacion_socioeconomica, recomendaciones_tutor}.
            None si el docente no es tutor de ese estudiante.

        Lógica pendiente:
            - Verificar token y rol 'docente_tutor' (no aplica para docentes regulares).
            - Verificar que el estudiante esté asignado a este tutor.
            - Delegar a BDacademica.obtener_historial_tutor().
            - Registrar el acceso en auditoría (obligatorio por normativa de privacidad).
        """
        raise NotImplementedError("Por implementar: ver_historial_tutorado")
