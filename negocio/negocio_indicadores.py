from modelos.modelos import EconomicIndicatorModel
from datos import insertar_datos

def guardar_indicadores(datos: list):
    for item in datos:
        indicador = EconomicIndicatorModel(
            indicator_name=item.get("name"),
            value_date=item.get("date"),
            value=item.get("value"),
            consulta_date=item.get("consulta_date"),
            usuario_id=item.get("usuario_id"),
            fuente=item.get("fuente")
        )
        insertar_datos.insertar_indicador(indicador)