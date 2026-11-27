import pandas as pd
from google.adk.agents import Agent

def resumen_datos(ruta_csv: str) -> dict:
    """Lee un CSV y devuelve filas, columnas y datos faltantes por columna."""
    df = pd.read_csv(ruta_csv)
    return {
        "filas": len(df),
        "columnas": list(df.columns),
        "faltantes": df.isna().sum().to_dict(),
    }

root_agent = Agent(
    name="agente_datos",
    model="gemini-3.5-flash-lite",
    description="Analiza archivos CSV y detecta datos faltantes.",
    instruction=(
        "Eres un asistente de análisis de datos. Cuando el usuario te dé "
        "la ruta de un CSV, usa la herramienta resumen_datos y explica "
        "los resultados en español, de forma clara y corta."
    ),
    tools=[resumen_datos],
)
