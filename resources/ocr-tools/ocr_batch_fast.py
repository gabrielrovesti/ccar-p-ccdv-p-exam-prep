import os
import sys
import pytesseract
from PIL import Image

# --- Configurazione ---
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
LINGUA = "eng"
ESTENSIONI = (".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".tif", ".gif", ".webp")

def ocr_cartella(percorso_input, percorso_output, ricorsivo=True):
    # 1) Raccoglie tutte le immagini
    immagini = []
    if ricorsivo:
        for root, _, files in os.walk(percorso_input):
            for f in files:
                if f.lower().endswith(ESTENSIONI):
                    immagini.append(os.path.join(root, f))
    else:
        for f in os.listdir(percorso_input):
            p = os.path.join(percorso_input, f)
            if os.path.isfile(p) and f.lower().endswith(ESTENSIONI):
                immagini.append(p)

    immagini.sort()
    print(f"Trovate {len(immagini)} immagini in {percorso_input}")
    if not immagini:
        return

    # 2) Apre il file di output in append (crea se non esiste)
    with open(percorso_output, "a", encoding="utf-8") as out:
        for i, img_path in enumerate(immagini, 1):
            nome_rel = os.path.relpath(img_path, percorso_input)
            try:
                img = Image.open(img_path)
                testo = pytesseract.image_to_string(img, lang=LINGUA).strip()

                # Separatore chiaro tra un'immagine e l'altra
                out.write(f"\n{'=' * 70}\n")
                out.write(f"### FILE: {nome_rel}\n")
                out.write(f"{'=' * 70}\n")
                out.write(testo + "\n")

                print(f"[{i}/{len(immagini)}] OK   {nome_rel}  ({len(testo)} chars)")
            except Exception as e:
                out.write(f"\n{'=' * 70}\n")
                out.write(f"### FILE: {nome_rel}\n")
                out.write(f"{'=' * 70}\n")
                out.write(f"[ERRORE OCR: {e}]\n")
                print(f"[{i}/{len(immagini)}] ERR  {nome_rel}  -> {e}")

    print(f"\nFatto. Risultati salvati in: {percorso_output}")


if __name__ == "__main__":
    # Percorso di input: da argomento CLI oppure chiesto interattivamente
    if len(sys.argv) >= 2:
        percorso_input = sys.argv[1]
    else:
        percorso_input = input("Percorso della cartella con le immagini: ").strip().strip('"')

    # Percorso di output: default nella cartella dello script
    if len(sys.argv) >= 3:
        percorso_output = sys.argv[2]
    else:
        percorso_output = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "risultati_ocr.txt"
        )

    if not os.path.isdir(percorso_input):
        print(f"ERRORE: la cartella '{percorso_input}' non esiste.")
        sys.exit(1)

    ocr_cartella(percorso_input, percorso_output, ricorsivo=True)