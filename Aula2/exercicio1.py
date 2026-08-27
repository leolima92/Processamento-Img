import pathlib
from PIL import Image
import PySimpleGUI as sg
import urllib.request
import os 

layout = [
   [sg.Menu([
       ["Arquivos", ["Abrir", "Salvar", "Fechar", "URL"]],
       ["Sobre",["Versão"]]
       
   ])],

    [sg.Image(key="-IMAGE-", size=(800,600))]
   
]

window = sg.Window('Aplicativo de image', layout, finalize=True)

def image_converter(input_file_path, output_file_path):
    image = Image.open(input_file_path)
    image.save(output_file_path)
    original_suffix = pathlib.Path(input_file_path).suffix
    new_suffix = pathlib.Path(output_file_path).suffix
    print(f"Convertendo{input_file_path} de {original_suffix} para {new_suffix}")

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
    if event == "URL":
        url = sg.popup_get_text("Digite a URL da imagem")
        if url:
            try:
                arquivo_temporario = "temp_baixado.img"
                urllib.request.urlretrieve(url, arquivo_temporario)
                window["-IMAGE-"].update(filename=arquivo_temporario)
                image_converter(arquivo_temporario, "imagem_convertida.png")
                window["-IMAGE-"].update(filename="imagem_convertida.png")
            except Exception as e:
                sg.popup(f"Erro ao baixar a imagem: {e}")
    if event == "Salvar":
        file = sg.popup_get_file("Salvar imagem como", save_as=True, file_types=(("PNG", "*.png"), ("JPEG", "*.jpg"), ("Todos os arquivos", "*.*")))
        if file:
            sg.FileSaveAs()
window.close()
