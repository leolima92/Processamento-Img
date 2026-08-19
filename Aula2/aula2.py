import PySimpleGUI as sg

layout = [
    [sg.Text("Digite um valor")],
    [sg.InputText(key='-INPUT-')],
    [sg.Button("Mostrar valor")],
]

window = sg.Window("PhotoShopee", layout)

while True:
    event, value = window.read()
    if event == sg.WINDOW_CLOSED:
        break
    if event == "Mostrar valor":
        text = value["-INPUT-"]
        sg.popup(f"O texto digitado é: {text}")
window.close()

    
   