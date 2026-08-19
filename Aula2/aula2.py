import PySimpleGUI as sg

layout = [
    [sg.Text("Salve quebrada")],
    [sg.Button("Ok")]
]

window = sg.Window("PhotoShopee", layout)

while True:
    event, value = window.read()
    if event == sg.WINDOW_CLOSED or event == "Ok":
        break

window.close()

    
   