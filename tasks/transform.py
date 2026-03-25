from datetime import datetime
def transform(data):
    """
    Transformamos la data del API de RestCountries
    """
    transform_data = []
    for user in data:
        # Manejo seguro de cada campo
        nombre = user.get("name", {}).get("common", "Desconocido")

        # Capital puede ser lista vacía o no existir
        capitales = user.get("capital", [])
        capital = capitales[0] if capitales else "Sin capital"

        region = user.get("region", "Sin región")
        poblacion = user.get("population", 0)

        transform_data.append((nombre, capital, region, poblacion))
    return transform_data