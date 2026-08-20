import os
import pathlib
import urllib.request
from PIL import Image
import PySimpleGUI as sg

layout = [
    [sg.Menu([
        ["Arquivos", ["Abrir", "Salvar", "Fechar", "URL"]],
        ["Sobre", ["Versão"]]
    ])],
    [sg.Image(key="-IMAGE-", size=(800, 600))]
]

window = sg.Window("PhotoShopee", layout)

def image_converter(input_file_path, output_file_path):
    image = Image.open(input_file_path)
    image.save(output_file_path, "PNG")
    original_suffix = pathlib.Path(input_file_path).suffix
    new_suffix = pathlib.Path(output_file_path).suffix
    print(f"Convertendo {input_file_path} de {original_suffix} para {new_suffix}")

while True:
    event, value = window.read()
    if event in (sg.WINDOW_CLOSED, "Fechar"):
        break

    if event == "Versão":
        sg.popup("Feito por Leonardo Lima")

    if event == "Abrir":
        file = sg.popup_get_file("Selecione uma imagem", file_types=(("Imagem", "*.jpg *.png"),))
        if file:
            window["-IMAGE-"].update(filename=file)

    if event == "URL":
        url = sg.popup_get_text("Digite a URL da imagem")
        if url:
            try:
                arquivo_temporario = "temp_baixado.img"
                arquivo_final_png = "temp_convertido.png"
                
                req = urllib.request.Request(
                    url, 
                    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
                )
                

                with urllib.request.urlopen(req) as response:
                    with open(arquivo_temporario, 'wb') as out_file:
                        out_file.write(response.read())
                
                # Converte e atualiza na interface
                image_converter(arquivo_temporario, arquivo_final_png)
                window["-IMAGE-"].update(filename=arquivo_final_png)
            
            except Exception as e:
                sg.popup(f"Erro ao processar a imagem da URL: {e}")

window.close()