# 🖱️ PyAutoGUI Test Tool – Switch Hands (Valorant)

**⚠️ Aviso importante:**  
Este programa foi criado com o intuito de testar funcionalidades do [PyAutoGUI](https://pyautogui.readthedocs.io/), **sem fins maliciosos**.  
> O Valorant **não permite o uso de aplicativos de terceiros**, mesmo que não ofereçam vantagem competitiva.  
**Use por sua conta e risco – você pode ser banido ou suspenso.**

---

## 💡 Como surgiu a ideia

Recentemente reabri o CS após muito tempo e redescobri algo que sempre achei genial: **o console**.  
A liberdade que a Valve oferece aos jogadores, seja através da aba de comunidade (criação de mapas, mods etc.), seja pelo terminal de comandos, mostra o quanto eles valorizam a personalização da experiência de jogo.

Comparado a isso, é uma pena que o Valorant, mesmo sendo tão polido, **não ofereça algo semelhante**.

Foi daí que surgiu a ideia: criar uma função parecida com o comando `switchhands`, que alterna a mão da arma no CS, só que no Valorant.

---

## 🧪 Teste com PyAutoGUI

A ideia era simples: **simular um clique ou atalho de teclado** que pudesse alternar a mão da arma no Valorant – caso a função existisse ou pudesse ser simulada.  
Infelizmente, descobri que **o Valorant não reconhece os cliques simulados pelo PyAutoGUI**, o que inviabiliza o uso direto.

---

## ⚙️ Instalação

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/nome-do-repo.git
cd nome-do-repo
```

2. Instale as dependências:

```bash
pip install pyautogui
```

---

## ▶️ Como usar

> ⚠️ **Recomenda-se NÃO executar enquanto o Valorant está aberto.**

Execute o script com:

```bash
python switchhands.py
```

---

## 🧾 Exemplo de Código

```python
import pyautogui
import time

# Espera para o usuário posicionar o cursor
print("Iniciando em 5 segundos... posicione-se.")
time.sleep(5)

pyautogui.click(x= , y= )
pyautogui.click(x= , y= )
pyautogui.click(x= , y= )
pyautogui.click(x= , y= )
```

---

## 🛡️ Disclaimer

Este projeto **não promove nem apoia trapaças ou hacks** em jogos online.  
O objetivo é **educacional**, voltado para aprendizado de automação com Python.  
**Você é o único responsável pelo uso deste código.**
