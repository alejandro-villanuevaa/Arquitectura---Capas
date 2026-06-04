# infraestructura/sincronizacion_offline.py
#
# Componente: SincronizacionOffline
# Capa: Infraestructura
# Responsabilidad: Permite que la sede rural opere con datos locales cuando no hay
#                  conectividad y sincroniza los cambios al recuperar la conexión.
# Usado por: Portal web / PWA, BD académica.


class SincronizacionOffline:
    """
    Módulo crítico para la sede rural con conectividad limitada e intermitente.

    Estrategia:
        - Cuando hay conexión: opera en modo normal contra la BD central.
        - Cuando no hay conexión: escribe en una cola local y marca operaciones como 'pendientes'.
        - Al recuperar conexión: sincroniza la cola en orden cronológico y resuelve conflictos.

    Depende de: BDacademica (capa de datos)
    """

    def __init__(self, bd_academica):
        self._bd_academica = bd_academica  # BDacademica
        # Cola local de operaciones pendientes: lista de {operacion, datos, timestamp}
        self._cola_pendientes = []

    def verificar_conectividad(self) -> bool:
        """
        Verifica si hay conexión activa con el servidor central.

        Retorna:
            True si hay conectividad con la BD central, False si está offline.

        Lógica pendiente:
            - Realizar un ping o health-check liviano al servidor central.
            - Actualizar el estado interno de conectividad.
        """
        raise NotImplementedError("Por implementar: verificar_conectividad")

    def encolar_operacion(self, operacion: str, datos: dict) -> str:
        """
        Almacena una operación pendiente de sincronización en la cola local.
        Se llama automáticamente cuando el sistema detecta que está offline.

        Parámetros:
            operacion: Nombre de la operación (ej. 'registrar_inasistencia').
            datos:     Diccionario con los parámetros de la operación.

        Retorna:
            ID único de la operación encolada, para rastreo posterior.

        Lógica pendiente:
            - Guardar la operación en almacenamiento local persistente (SQLite local o archivo).
            - Asignar timestamp y ID único.
            - Notificar al usuario que la operación quedó encolada y se sincronizará.
        """
        raise NotImplementedError("Por implementar: encolar_operacion")

    def sincronizar(self) -> dict:
        """
        Procesa y envía al servidor central todas las operaciones encoladas.
        Se ejecuta automáticamente al detectar recuperación de conectividad.

        Retorna:
            dict con {sincronizadas, fallidas, conflictos} como resumen del proceso.

        Lógica pendiente:
            - Ordenar la cola por timestamp ascendente.
            - Para cada operación pendiente: intentar aplicarla en la BD central.
            - Si hay conflicto (otro usuario modificó el mismo registro): aplicar política
              de resolución (la operación más reciente del servidor tiene precedencia para
              datos académicos; la operación local tiene precedencia para inasistencias).
            - Limpiar de la cola las operaciones sincronizadas exitosamente.
            - Registrar en auditoría las operaciones sincronizadas.
        """
        raise NotImplementedError("Por implementar: sincronizar")

    def obtener_estado_cola(self) -> dict:
        """
        Retorna el estado actual de la cola de operaciones pendientes.

        Retorna:
            dict con {total_pendientes, operacion_mas_antigua, espacio_disponible_kb}.

        Lógica pendiente:
            - Consultar el almacenamiento local.
            - Calcular el tiempo desde la operación más antigua (alerta si supera 72h).
        """
        raise NotImplementedError("Por implementar: obtener_estado_cola")
