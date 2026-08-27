from datetime import datetime
import PySimpleGUI as sg
from PIL import Image
import io
import os
from PIL.ExifTags import TAGS, GPSTAGS

image_atual = None
image_path = None


def resize_image(img):
    img = img.resize((800, 600), Image.Resampling.LANCZOS)
    return img


def to_decimal(dms, ref):
    """Converte coordenadas GPS de DMS (graus, minutos, segundos) para decimal."""
    degrees, minutes, seconds = dms
    decimal = float(degrees) + (float(minutes) / 60.0) + (float(seconds) / 3600.0)
    if ref in ["S", "W"]:
        decimal = -decimal
    return decimal


def get_gps_coordinates(img):
    """Extrai latitude/longitude de uma imagem PIL, se existirem."""
    exif = img.getexif()

    # O GPS fica em um IFD separado (tag 0x8825 = GPSInfo)
    gps_ifd = exif.get_ifd(0x8825)
    if not gps_ifd:
        return None

    gps_info = {}
    for key, value in gps_ifd.items():
        tag = GPSTAGS.get(key, key)
        gps_info[tag] = value

    if "GPSLatitude" not in gps_info or "GPSLongitude" not in gps_info:
        return None

    lat = to_decimal(gps_info["GPSLatitude"], gps_info.get("GPSLatitudeRef", "N"))
    lon = to_decimal(gps_info["GPSLongitude"], gps_info.get("GPSLongitudeRef", "E"))

    return lat, lon


def open_image(filename, window):
    global image_atual, image_path
    image_path = filename
    image_atual = Image.open(filename)

    resized_img = resize_image(image_atual)

    img_bytes = io.BytesIO()
    resized_img.save(img_bytes, format='PNG')
    window['-IMAGE-'].update(data=img_bytes.getvalue())

    # Atualiza a localização na tela
    coords = get_gps_coordinates(image_atual)
    if coords:
        lat, lon = coords
        maps_url = f"https://www.google.com/maps?q={lat},{lon}"
        window['-GPS-'].update(f"Lat: {lat:.6f}  Lon: {lon:.6f}\n{maps_url}")
    else:
        window['-GPS-'].update("Nenhuma informação de GPS encontrada nesta imagem.")


# ---------- Layout da janela ----------
layout = [
    [sg.Text("Selecione uma imagem:"), sg.Input(key='-FILE-', enable_events=True),
     sg.FileBrowse(file_types=(("Imagens", "*.jpg *.jpeg *.png *.tiff"),))],
    [sg.Image(key='-IMAGE-')],
    [sg.Multiline(key='-GPS-', size=(60, 3), disabled=True)]
]

window = sg.Window('Visualizador de Imagem com GPS', layout, finalize=True)

# ---------- Loop de eventos ----------
while True:
    event, values = window.read()
    if event == sg.WIN_CLOSED:
        break
    if event == '-FILE-' and values['-FILE-']:
        open_image(values['-FILE-'], window)

window.close()