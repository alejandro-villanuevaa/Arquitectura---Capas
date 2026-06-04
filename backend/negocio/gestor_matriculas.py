# negocio/gestor_matriculas.py
#
# Componente: GestorMatriculas
# Capa: Negocio
# Responsabilidad: Controla la apertura, ejecución y cierre del proceso de matrícula;
#                  aplica cupos y fechas.
# Usado por: Estudiante (vía Portal web/PWA), Registro académico (vía Panel administrativo).


from datos.bd_academica import BDacademica
from backend.negocio.motor_reglas_academicas import MotorReglasAcademicas
from backend.integracion.conector_pagos import ConectorPagos


class GestorMatriculas:
    """
    Componente central del proceso de matrícula académica.

    Coordina la apertura escalonada por sede y facultad para reducir
    el pico de carga simultáneo (estrategia de mitigación del riesgo
    de rendimiento aceptado en la decisión arquitectónica).

    Depende de: BDacademica, MotorReglasAcademicas, ConectorPagos
    """

    def __init__(self, bd_academica: BDacademica,
                 motor_reglas: MotorReglasAcademicas,
                 conector_pagos: ConectorPagos):
        self._bd = bd_academica               # BDacademica
        self._motor_reglas = motor_reglas     # MotorReglasAcademicas
        self._conector_pagos = conector_pagos  # ConectorPagos

    def abrir_periodo(self, fecha_inicio: str, fecha_cierre: str,
                      apertura_escalonada: list = None) -> dict:
        """
        Abre el período de matrícula con las fechas establecidas.

        Parámetros:
            fecha_inicio:        Fecha de apertura general (ISO 8601, ej. '2026-07-01').
            fecha_cierre:        Fecha de cierre del período (ISO 8601).
            apertura_escalonada: Lista de dicts {sede_o_facultad, fecha_apertura_especifica}
                                 para apertura diferenciada por grupos (mitiga pico de carga).

        Retorna:
            dict con {exito: bool, id_periodo, mensaje, fecha_inicio, fecha_cierre}.

        Lógica pendiente:
            - Verificar que no haya un período activo antes de abrir uno nuevo.
            - Registrar el período en BD con sus fechas.
            - Configurar las ventanas de apertura escalonada si se especifican.
            - Enviar notificación a todos los estudiantes y docentes sobre la apertura.
        """
        raise NotImplementedError("Por implementar: abrir_periodo")

    def matricular_estudiante(self, id_estudiante: str, id_grupo: str) -> dict:
        """
        Matricula a un estudiante en un grupo-materia.

        Parámetros:
            id_estudiante: Código del estudiante.
            id_grupo:      Identificador del grupo (incluye materia y horario).

        Retorna:
            dict con {exito: bool, mensaje: str, id_matricula: str}.
            En caso de error: {exito: False, motivo: str, detalle: str}.

        Lógica pendiente:
            - Verificar que el período de matrícula esté abierto para la sede del estudiante.
            - Delegar a MotorReglasAcademicas la validación de elegibilidad.
            - Verificar estado financiero del estudiante.
            - Verificar cupo disponible en el grupo (operación atómica con bloqueo).
            - Registrar la matrícula en BDacademica.
            - Retornar confirmación con horario y grupo asignado.
        """
        raise NotImplementedError("Por implementar: matricular_estudiante")

    def cancelar_matricula(self, id_estudiante: str, id_grupo: str,
                           motivo: str) -> dict:
        """
        Cancela la matrícula de un estudiante en un grupo, dentro del período permitido.

        Parámetros:
            id_estudiante: Código del estudiante.
            id_grupo:      Identificador del grupo a cancelar.
            motivo:        Razón de la cancelación (requerido para trazabilidad).

        Retorna:
            dict con {exito: bool, mensaje: str, reembolso_aplicable: bool}.

        Lógica pendiente:
            - Verificar que la cancelación sea dentro del período permitido (ej. primeras 2 semanas).
            - Eliminar el registro de matrícula (o marcarlo como 'cancelado').
            - Devolver el cupo al grupo.
            - Si aplica reembolso: iniciar proceso con ConectorPagos.
        """
        raise NotImplementedError("Por implementar: cancelar_matricula")

    def consultar_estado_matricula(self, id_estudiante: str) -> dict:
        """
        Retorna el estado actual de la matrícula del estudiante en el período vigente.

        Parámetros:
            id_estudiante: Código del estudiante.

        Retorna:
            dict con {periodo, materias_matriculadas: list, creditos_total,
                      estado_financiero, fecha_matricula}.

        Lógica pendiente:
            - Consultar BDacademica para el período activo.
            - Incluir el horario consolidado de todas las materias matriculadas.
            - Incluir el estado del pago financiero desde ConectorPagos.
        """
        raise NotImplementedError("Por implementar: consultar_estado_matricula")

    def cerrar_periodo(self) -> dict:
        """
        Cierra el período de matrícula activo.

        Retorna:
            dict con {periodo_cerrado, total_matriculados, total_grupos_con_cupo_sobrante,
                      grupos_cancelados_por_minimo}.

        Lógica pendiente:
            - Marcar el período como 'cerrado' en BD.
            - Identificar grupos que no alcanzaron el mínimo de estudiantes y cancelarlos.
            - Notificar a los estudiantes afectados por cancelación de grupos.
            - Generar resumen para el área de Registro Académico.
        """
        raise NotImplementedError("Por implementar: cerrar_periodo")
