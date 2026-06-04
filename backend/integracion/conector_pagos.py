# integracion/conector_pagos.py
#
# Componente: ConectorPagos
# Capa: Integración
# Responsabilidad: Integra la pasarela de pago externa para la matrícula financiera.
# Usado por: GestorMatriculas.
#
# NOTA: La pasarela de pago es un sistema de terceros con API propia.
#       Debe operar dentro del territorio nacional (convenio MEN).


class ConectorPagos:
    """
    Adaptador entre el sistema SIRU y la pasarela de pago externa.

    Encapsula la comunicación con el proveedor de pagos para que cualquier
    cambio de proveedor solo requiera modificar este componente, sin tocar
    la lógica de negocio.

    Depende de: ninguno (depende de la API externa de la pasarela)
    """

    def __init__(self, url_api: str, api_key: str, timeout_segundos: int = 30):
        self._url_api = url_api
        self._api_key = api_key          # Se almacena cifrado; nunca en texto plano
        self._timeout = timeout_segundos

    def iniciar_pago(self, id_estudiante: str, valor: float,
                     concepto: str, id_periodo: str) -> dict:
        """
        Inicia una transacción de pago de matrícula financiera.

        Parámetros:
            id_estudiante: Código del estudiante que realiza el pago.
            valor:         Monto a cobrar en pesos colombianos.
            concepto:      Descripción del concepto de pago (ej. 'Matrícula 2026-2').
            id_periodo:    Identificador del período académico.

        Retorna:
            dict con {id_transaccion, url_pago, expira_en, codigo_referencia}.
            El estudiante es redirigido a url_pago para completar el pago.

        Lógica pendiente:
            - Construir la solicitud según el formato de la API de la pasarela.
            - Enviar la petición con timeout configurado.
            - Almacenar el id_transaccion internamente para posterior verificación.
            - Si la pasarela no responde: registrar el error y retornar mensaje amigable.
        """
        raise NotImplementedError("Por implementar: iniciar_pago")

    def verificar_estado_pago(self, id_transaccion: str) -> dict:
        """
        Consulta el estado actual de una transacción de pago.

        Parámetros:
            id_transaccion: Identificador de la transacción retornado por iniciar_pago.

        Retorna:
            dict con {estado, timestamp, valor_pagado, metodo_pago, recibo_url}.
            Estado puede ser: 'pendiente', 'aprobado', 'rechazado', 'expirado'.

        Lógica pendiente:
            - Consultar la API de la pasarela con el id_transaccion.
            - Si el estado es 'aprobado': actualizar el estado financiero del estudiante en BD.
            - Registrar el resultado en auditoría de pagos.
        """
        raise NotImplementedError("Por implementar: verificar_estado_pago")

    def procesar_reembolso(self, id_transaccion: str, valor: float,
                           motivo: str) -> dict:
        """
        Solicita el reembolso de una transacción aprobada.
        Se usa cuando un estudiante cancela su matrícula dentro del período permitido.

        Parámetros:
            id_transaccion: Identificador de la transacción original.
            valor:          Monto a reembolsar (puede ser parcial).
            motivo:         Razón del reembolso para el registro.

        Retorna:
            dict con {exito, id_reembolso, valor_reembolsado, dias_estimados}.

        Lógica pendiente:
            - Verificar que la transacción original esté en estado 'aprobado'.
            - Enviar solicitud de reembolso a la API de la pasarela.
            - Registrar el reembolso en auditoría.
        """
        raise NotImplementedError("Por implementar: procesar_reembolso")

    def consultar_historial_pagos(self, id_estudiante: str) -> list:
        """
        Retorna el historial de pagos de un estudiante.

        Parámetros:
            id_estudiante: Código del estudiante.

        Retorna:
            Lista de dicts con {id_transaccion, fecha, concepto, valor,
                                estado, recibo_url}.

        Lógica pendiente:
            - Consultar el historial local almacenado (no depender de la API externa
              para el historial, ya que la disponibilidad de terceros no está garantizada).
        """
        raise NotImplementedError("Por implementar: consultar_historial_pagos")
