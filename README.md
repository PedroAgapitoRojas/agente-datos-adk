# Agente de análisis de datos con Google ADK

Agente en Python que recibe un CSV, detecta los datos faltantes con pandas y explica el resultado en español. Nació de lo que aprendí en el DevFest Lima 2026 (Google Developer Groups) y de mis cursos de Python y datos en Platzi.

![Conversación con el agente](captura.png)

## Cómo funciona
- `agente_datos/agent.py` define el agente y la herramienta `resumen_datos`, escrita con pandas.
- El agente decide cuándo llamar a la herramienta y redacta la respuesta.

## Cómo ejecutarlo
1. `conda env create -f environment.yml`
2. `conda activate agente-datos`
3. Crea `agente_datos/.env` con `GOOGLE_GENAI_USE_VERTEXAI=FALSE` y `GOOGLE_API_KEY=tu_llave`. Nunca subas este archivo.
4. Desde la carpeta que contiene `agente_datos`, ejecuta `adk web` y abre `http://localhost:8000`
5. Pregunta: "Analiza el archivo datos.csv. ¿Qué columnas tienen datos faltantes?"

## Nota sobre el modelo
El modelo se configura en `agent.py` (`model="..."`). Los nombres cambian con el tiempo: si aparece un error 404 o 503, usa otro modelo disponible para tu llave en Google AI Studio.

## Conclusiones
Este proyecto representa mi primer paso en el desarrollo de agentes inteligentes. Me inspiré en la energía de la comunidad vista en el DevFest Lima 2026 y estoy emocionado por seguir aprendiendo y construyendo mucho más.

## Autor
Pedro Jaramillo Rojas Agapito, estudiante de Ingeniería de Sistemas.

¿Qué tal se ve? ¿Está todo listo para subirlo definitivamente a GitHub? y construyendo mucho más.

## Autor
Pedro Jaramillo Rojas Agapito, estudiante de Ingeniería de Sistemas.
