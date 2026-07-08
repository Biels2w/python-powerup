import pyautogui
import time
import pandas

# pyautogui.click -> clica
# pyautogui.write -> escreve um texto
# pyautogui.press -> aperta uma tecla
# pyautogui.hotkey -> aperta um atalho (hotkey)

pyautogui.PAUSE = 0.6
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

pyautogui.click(x=538, y=83)
pyautogui.write(link)
pyautogui.press("enter")
time.sleep(2) # pausa maior para o site carregar

pyautogui.click(x=694, y=506)
pyautogui.write("pythonteste@gmail.com")
pyautogui.press("tab") # passar para o próximo campo 
pyautogui.write("Senhaforte")
pyautogui.press("tab") #passar para o próximo botão
pyautogui.press("enter")
time.sleep(2)

tabela = pandas.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index:

    pyautogui.click(x=780, y=352)
    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(codigo) #digita o código
    pyautogui.press("tab") # passa para o prócimo campo

    marca = tabela.loc[linha, "marca"]
    pyautogui.write(marca) # digita a marca
    pyautogui.press("tab")

    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(tipo) # digita o tipo
    pyautogui.press("tab")

    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria) # digita a categoria
    pyautogui.press("tab")

    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco) # digita o preco_unitarioA
    pyautogui.press("tab")

    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo) # digita o custo
    pyautogui.press("tab")

    obs = tabela.loc[linha, "obs"]
    if obs != "nan":
        pyautogui.write(str(obs)) # digita a observação
    pyautogui.press("tab") # passar para o botão enviar

    pyautogui.press("enter")

    pyautogui.scroll(5000)




