import PySimpleGUI as sg
layout = [
   [sg.Menu([
       ["Arquivos", ["Abrir", "Salvar", "Fechar"]],
       ["Sobre",["Versão"]]
   ])],

    [sg.Image(key="-IMAGE-", size=(800,600))]
   
]

window = sg.Window("PhotoShopee", layout)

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

window.close()

    
   