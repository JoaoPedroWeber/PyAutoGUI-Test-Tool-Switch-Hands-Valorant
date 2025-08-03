# 🖱️ PyAutoGUI Test Tool – Switch Hands (Valorant)

**⚠️ Important Notice:**  
This program was created to test functionalities of [PyAutoGUI](https://pyautogui.readthedocs.io/), **with no malicious intent**.  
> Valorant **does not allow third-party apps**, even if they don't provide competitive advantage.  
**Use at your own risk – you may be banned or suspended.**

---

## 💡 How the idea came about

I recently reopened CS after a long time and rediscovered something I always found brilliant: **the console**.  
The freedom Valve gives players, whether through the community tab (maps, mods, etc.) or the command terminal, shows how much they value personalizing the gaming experience.

Compared to that, it's a shame Valorant, despite being so polished, **doesn't offer something similar**.

That's where the idea came from: to create a function similar to the `switchhands` command, which swaps the weapon hand in CS, but for Valorant.

---

## 🧪 Testing with PyAutoGUI

The idea was simple: **simulate a click or keyboard shortcut** that could switch the weapon hand in Valorant – if the function existed or could be simulated.  
Unfortunately, I found that **Valorant does not recognize clicks simulated by PyAutoGUI**, which makes direct use impossible.

---

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

2. Install dependencies:

```bash
pip install pyautogui
```

---

## ▶️ How to use

> ⚠️ **It is recommended NOT to run while Valorant is open.**

Run the script with:

```bash
python switchhands.py
```

---

## 🧾 Example Code

```python
import pyautogui
import time

# Wait for the user to position the cursor
print("Starting in 5 seconds... get ready.")
time.sleep(5)

pyautogui.click(x= , y= )
pyautogui.click(x= , y= )
pyautogui.click(x= , y= )
pyautogui.click(x= , y= )
```

---

## 🛡️ Disclaimer

This project **does not promote or support cheating or hacking** in online games.  
The goal is **educational**, aimed at learning automation with Python.  
**You are solely responsible for how you use this code.**
