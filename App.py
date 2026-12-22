import random
import tkinter as tk
from google import genai

SLEEP_TIME = 9  # 15 minut


class FileReader:
    def __init__(self, delimiter=";"):
        self.delimiter = delimiter

    def loadWords(self):
        with open("words.txt") as file:
            return file.readline().strip()

    def loadKey(self):
        with open(".env") as file:
            line = file.readline().strip()
        return line[line.index("=") + 1:]

    def parseWords(self, words_line):
        return words_line.split(self.delimiter)


class AIClient:
    def __init__(self, key):
        self.client = genai.Client(api_key=key)
        self.interaction = self.client.chats.create(model='gemini-3.1-flash-lite')

    def askAI(self, user_answer, word):
        prompt = (
            f"{user_answer} je toto definicia slova {word} ? "
            "Ak ano napis presne 'Ano' ak nie odpovedaj co je spravna definicia maximalne dvoma riadkami"
        )
        return self.interaction.send_message(prompt).text or ""


class GuiApp:
    def __init__(self, root, word, ai_client):
        self.root = root
        self.word = word
        self.ai_client = ai_client

        self.text1 = tk.Label(root, text=f"Čo znamená {self.word} ?")
        self.response = tk.StringVar()
        self.inputField = tk.Entry(root, textvariable=self.response)
        self.button1 = tk.Button(root, text="Submit", command=self.submit)
        self.button2 = tk.Button(root, text="Exit", command=self.exitApp)
        self.text2 = tk.Label(root, text=" ", wraplength=400)

    def draw(self):
        self.text1.grid(column=0, row=0)
        self.inputField.grid(column=0, row=1)
        self.button1.grid(column=0, row=2)
        self.text2.grid(column=0, row=3)

    def submit(self):
        answer = self.ai_client.askAI(self.response.get(), self.word)
        self.text2.config(text=answer)
        if answer.strip() == "Ano":
            self.showEndButton()

    def showEndButton(self):
        self.button2.grid(column=1, row=2)

    def exitApp(self):
        self.root.withdraw()
        self.root.after(SLEEP_TIME * 1000, self.root.deiconify)


root = tk.Tk()

reader = FileReader(delimiter=";")
key = reader.loadKey()
words_line = reader.loadWords()
words_list = reader.parseWords(words_line)

random_word = random.choice(words_list)
ai_client = AIClient(key=key)

gui = GuiApp(root, random_word, ai_client)
gui.draw()

root.mainloop()