import pdfplumber
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

# 1. rutas
ruta_carpeta = os.path.dirname(__file__)
nombre_archivo = "evaluacion.pdf" 
ruta_pdf = os.path.join(ruta_carpeta, nombre_archivo)

# 2. Configuración de la key
MI_API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=MI_API_KEY)

print("Bot iniciado. Extrayendo texto del documento...")

# 3. Extraccion el texto del PDF usando pdfplumber
texto_completo = ""
with pdfplumber.open(ruta_pdf) as pdf:
    for pagina in pdf.pages:
        texto = pagina.extract_text()
        if texto:
            texto_completo += texto + "\n"

# 4. Revision del texto
if texto_completo.strip() == "":
    print("No se pudo extraer texto. ¿El PDF es una imagen escaneada?")
else:
    print("Texto extraído con éxito. Enviando reporte a la Inteligencia Artificial...")
    
    # 5. Prompt (orden) para la IA
    instrucción = (
        "Actúa como un asistente administrativo experto. Analiza el siguiente texto "
        "extraído de un documento PDF. Dime de forma muy breve y resumida (máximo 3 líneas) "
        "QUÉ TIPO de documento es (ej: examen médico, informe de notas, factura, etc.), "
        "a quién pertenece si aparece un nombre, y de qué trata principalmente.\n\n"
        f"TEXTO DEL DOCUMENTO:\n{texto_completo}"
    )

    # 6. proceso de informacion GEMINI
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=instrucción,
    )

    # 7. respuesta GEMINI
    print("\n================ RESPUESTA DE LA IA ================")
    print(response.text)
    print("====================================================\n")

print("Proceso de análisis finalizado.")