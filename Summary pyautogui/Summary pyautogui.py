# pip install pyautogui
import pyautogui
import time

#pegar posiçoes 
print(pyautogui.size())
print(pyautogui.position())

# funçoes do mouse

time.sleep(5)  #antes de clicar espere 5 segundos
pyautogui.click(x= 2, y= 2 ,clicks = 2) #clicar na posição e clicar duas vezes
pyautogui.moveTo() #mover mouse ao invés de simplismente "teleportar"
pyautogui.drag() #arrastar algo de um lugar para o outro
pyautogui.PAUSE() #pausa depois da execução de um codigo 