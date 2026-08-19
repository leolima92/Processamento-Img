import PySimpleGUI as sg

layout = [
   [sg.Menu([
       ["Arquivos", ["Abrir", "Salvar", "Fechar"]],
       ["Sobre",["Versão"]]
   ])],

    [sg.Image(key="-IMAGE", size=(800,600))]
   
]

window = sg.Window("PhotoShopee", layout)

while True:
    event, value = window.read()
    if event == sg.WINDOW_CLOSED:
        break
window.close()

    
   