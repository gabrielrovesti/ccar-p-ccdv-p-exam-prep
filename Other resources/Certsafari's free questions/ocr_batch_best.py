import os
import sys
import pytesseract
from PIL import Image, ImageOps

# --- Configurazione ---
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

TESSDATA_DIR = r"C:\Program Files\Tesseract-OCR\tessdata_best"
os.environ["TESSDATA_PREFIX"] = TESSDATA_DIR   # <-- fix: variabile d'ambiente, niente quoting

LINGUA = "eng"
ESTENSIONI = (".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".tif", ".gif", ".webp")

# Niente --tessdata-dir qui: lo passiamo via TESSDATA_PREFIX
CONFIG_OCR = "--oem 1 --psm 6"

PREPROCESS = False


def preprocess(img):
    """Grigio + contrasto automatico + upscale 2x. Utile solo se l'immagine è difficile."""
    img = img.convert("L")
    img = ImageOps.autocontrast(img, cutoff=1)
    img = img.resize((img.width * 2, img.height * 2), Image.LANCZOS)
    return img


def ocr_cartella(percorso_input, percorso_output, ricorsivo=True, preprocess_on=False):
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
    print(f"Config: {CONFIG_OCR}")
    print(f"Preprocessing: {'ON' if preprocess_on else 'OFF'}")
    if not immagini:
        return

    # 2) Apre il file di output in append (crea se non esiste)
    with open(percorso_output, "a", encoding="utf-8") as out:
        for i, img_path in enumerate(immagini, 1):
            nome_rel = os.path.relpath(img_path, percorso_input)
            try:
                img = Image.open(img_path)
                if preprocess_on:
                    img = preprocess(img)

                testo = pytesseract.image_to_string(
                    img, lang=LINGUA, config=CONFIG_OCR
                ).strip()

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
    # Controlla che tessdata_best esista; se no, avvisa e usa quello di default
    if not os.path.isfile(os.path.join(TESSDATA_DIR, "eng.traineddata")):
        print(f"ATTENZIONE: '{TESSDATA_DIR}\\eng.traineddata' non trovato.")
        print("Uso la versione 'fast' di default (qualità inferiore).")
        CONFIG_OCR = "--oem 1 --psm 6"

    # Argomenti CLI: [path_input] [path_output] [--preprocess]
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    preprocess_flag = "--preprocess" in sys.argv

    if len(args) >= 1:
        percorso_input = args[0]
    else:
        percorso_input = input("Percorso della cartella con le immagini: ").strip().strip('"')

    if len(args) >= 2:
        percorso_output = args[1]
    else:
        percorso_output = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "risultati_ocr.txt"
        )

    if not os.path.isdir(percorso_input):
        print(f"ERRORE: la cartella '{percorso_input}' non esiste.")
        sys.exit(1)

    ocr_cartella(
        percorso_input,
        percorso_output,
        ricorsivo=True,
        preprocess_on=preprocess_flag,
    )