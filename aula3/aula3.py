import pathlib
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS
import PySimpleGUI as sg
import urllib.request
import os 

layout = [
   [sg.Menu([
       ["Arquivos", ["Abrir", "Salvar", "Fechar", "URL"]],
       ["Sobre",["Versão", "Especificações da imagem"]]
       
   ])],
    [sg.Image(key="-IMAGE-", size=(800,600))]
   
]
window = sg.Window('Aplicativo de image', layout, finalize=True)

arquivo_atual = None  # guarda o caminho da imagem carregada atualmente

def image_converter(input_file_path, output_file_path):
    image = Image.open(input_file_path)
    image.save(output_file_path)
    original_suffix = pathlib.Path(input_file_path).suffix
    new_suffix = pathlib.Path(output_file_path).suffix
    print(f"Convertendo{input_file_path} de {original_suffix} para {new_suffix}")

def to_decimal(dms, ref):
    degrees, minutes, seconds = dms
    decimal = float(degrees) + (float(minutes) / 60.0) + (float(seconds) / 3600.0)
    if ref in ["S", "W"]:
        decimal = -decimal
    return decimal

def get_gps_coordinates(exif):
    gps_ifd = exif.get_ifd(0x8825)  # tag GPSInfo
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

def print_specs(filename):
    img = Image.open(filename)
    exif = img.getexif()

    print("=" * 50)
    print(f"Arquivo: {filename}")
    print(f"Tamanho em disco: {os.path.getsize(filename) / 1024:.1f} KB")
    print(f"Formato: {img.format}")
    print(f"Dimensões: {img.width} x {img.height} px")
    print(f"Modo de cor: {img.mode}")
    print("-" * 50)

    if exif:
        campos_interessantes = {
            271: "Fabricante",
            272: "Modelo da câmera",
            306: "Data/Hora",
            305: "Software",
            37386: "Distância focal",
            33434: "Tempo de exposição",
            33437: "Abertura (F)",
            34855: "ISO",
        }
        for tag_id, label in campos_interessantes.items():
            if tag_id in exif:
                print(f"{label}: {exif[tag_id]}")
    else:
        print("Nenhum dado EXIF encontrado.")

    print("-" * 50)

    coords = get_gps_coordinates(exif)
    if coords:
        lat, lon = coords
        print(f"Latitude: {lat:.6f}")
        print(f"Longitude: {lon:.6f}")
        print(f"Google Maps: https://www.google.com/maps?q={lat},{lon}")
    else:
        print("Nenhuma informação de GPS encontrada nesta imagem.")

    print("=" * 50)

while True:
    event, value = window.read()
    if event == sg.WINDOW_CLOSED:
        break
    if event == "Versão":
        sg.popup("Feito por Leonardo Lima")
    if event == "Abrir":
        file = sg.popup_get_file("Selecione uma imagem", file_types=(("Imagem", "*.jpg *.png"),))
        if file:
            window["-IMAGE-"].update(filename=file)
            arquivo_atual = file
    if event == "URL":
        url = sg.popup_get_text("Digite a URL da imagem")
        if url:
            try:
                arquivo_temporario = "temp_baixado.img"
                urllib.request.urlretrieve(url, arquivo_temporario)
                window["-IMAGE-"].update(filename=arquivo_temporario)
                image_converter(arquivo_temporario, "imagem_convertida.png")
                window["-IMAGE-"].update(filename="imagem_convertida.png")
                arquivo_atual = "imagem_convertida.png"
            except Exception as e:
                sg.popup(f"Erro ao baixar a imagem: {e}")
    if event == "Salvar":
        file = sg.popup_get_file("Salvar imagem como", save_as=True, file_types=(("PNG", "*.png"), ("JPEG", "*.jpg"), ("Todos os arquivos", "*.*")))
        if file:
            sg.FileSaveAs()
    if event == "Especificações da imagem":
        if arquivo_atual:
            print_specs(arquivo_atual)
        else:
            print("Nenhuma imagem carregada ainda.")
window.close()
