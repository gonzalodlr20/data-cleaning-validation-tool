import pandas as pd
from datetime import datetime

def normalice_column_name(df):
    """Normalizes a column name by stripping whitespace and converting to lowercase."""
    df.columns = [str(c).strip().lower() for c in df.columns]
    return df

def validate_row(row):
    error = []
    if pd.isna(row['producto']) or str(row['producto']).strip() == "":
        error.append("EMPTY_PRODUCT")
    try:
        cantidad = int(row["cantidad"])
        if cantidad <= 0:
            error.append("EMPTY_QUANTITY")
    except (ValueError, TypeError):
        error.append("INVALID_QUANTITY")

    try:
        precio = float(row["precio"])
        if precio < 0:
            error.append("NEGATIVE_PRICE")
    except (ValueError, TypeError):
        error.append("INVALID_PRICE")

    fecha = validar_fecha_formato(row["fecha"])
    if not fecha:
        error.append("INVALID_DATE")
    
    if error:
        return False, error, None
    clean_row = {
        'fecha': fecha,
        "producto": str(row["producto"]).strip(),
        "cantidad": cantidad,
        "precio": precio
    }
    return True, error, clean_row

def validar_fecha_formato(fecha_string, formatos=['%d/%m/%Y', '%Y-%m-%d']):
    """Valida que una fecha tenga uno de los formatos especificados.
    Retorna True si es válida en alguno de los formatos, False en caso contrario."""
    if pd.isna(fecha_string) or str(fecha_string).strip() == "":
        return None

    fecha_string = str(fecha_string).strip()

    for formato in formatos:
        try:
            dt = datetime.strptime(fecha_string, formato)
            return dt.strftime('%Y-%m-%d')  # formato normalizado
        except (ValueError, TypeError):
            continue
    return None