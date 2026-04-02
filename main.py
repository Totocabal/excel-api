from fastapi import FastAPI, UploadFile, File
from fastapi.responses import StreamingResponse
import pandas as pd
import matplotlib.pyplot as plt
import io

app = FastAPI()

@app.post("/generate-image")
async def create_image(file: UploadFile = File(...)):
    # 1. Lire le fichier Excel envoyé
    contents = await file.read()
    df = pd.read_excel(io.BytesIO(contents))

    # 2. Création de l'image avec Matplotlib
    fig, ax = plt.subplots(figsize=(10, len(df) * 0.6))
    ax.axis('off')
    
    table = ax.table(cellText=df.values, 
                     colLabels=df.columns, 
                     cellLoc='center', 
                     loc='center',
                     cellColours=[["#f2f2f2"]*len(df.columns)]*len(df)) # Gris léger pour le look

    # 3. Sauvegarder dans un buffer mémoire
    img_buffer = io.BytesIO()
    plt.savefig(img_buffer, format='png', bbox_inches='tight', dpi=150)
    img_buffer.seek(0)
    plt.close(fig)

    # 4. Renvoyer l'image directement
    return StreamingResponse(img_buffer, media_type="image/png")

@app.get("/")
def home():
    return {"message": "API Excel-to-Image opérationnelle !"}