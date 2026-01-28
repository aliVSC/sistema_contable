"""
Módulo libro_diario_refactor.
Este módulo implementa un libro diario contable siguiendo
buenas prácticas de calidad de software y el estándar PEP8.
"""
from typing import Dict, List


class LibroDiario:
    """
    Representa un libro diario contable.

    Permite registrar transacciones financieras y obtener
    resúmenes de ingresos y egresos.
    """

    def __init__(self) -> None:
        """Inicializa el libro diario con una lista vacía."""
        self.transacciones: List[Dict[str, float | str]] = []

    def agregar_transaccion(
        self,
        fecha: str,
        descripcion: str,
        monto: float,
        tipo: str,
    ) -> None:
        """
        Agrega una transacción al libro diario.

        :param fecha: Fecha de la transacción.
        :param descripcion: Descripción de la transacción.
        :param monto: Monto positivo de la transacción.
        :param tipo: Tipo de transacción ('ingreso' o 'egreso').
        :raises ValueError: Si los datos son inválidos.
        """

        if tipo not in ("ingreso", "egreso"):
            raise ValueError("El tipo debe ser 'ingreso' o 'egreso'.")

        if monto <= 0:
            raise ValueError("El monto debe ser mayor que cero.")

        self.transacciones.append(
            {
                "fecha": fecha,
                "descripcion": descripcion,
                "monto": monto,
                "tipo": tipo,
            }
        )

    def calcular_resumen(self) -> Dict[str, float]:
        """
        Calcula el total de ingresos y egresos.

        :return: Diccionario con los totales de ingresos y egresos.
        """

        total_ingresos = 0.0
        total_egresos = 0.0

        for transaccion in self.transacciones:
            if transaccion["tipo"] == "ingreso":
                total_ingresos += transaccion["monto"]
            else:
                total_egresos += transaccion["monto"]

        return {
            "total_ingresos": total_ingresos,
            "total_egresos": total_egresos,
        }
