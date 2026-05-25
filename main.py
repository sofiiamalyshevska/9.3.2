import keyboard
class KeyboardListener:
    def update(self, key):
        pass
class KeyLogger(KeyboardListener):
    def update(self, key):
        print(f"Натиснуто таку клавішу: {key}")
class KeyFileLogger(KeyboardListener):
    def update(self, key):
        with open("keys.txt","a") as file:
            file.write(key + " ")
class KeyboardSpy:
    def __init__(self):
        self.listeners = []
    def add_listener(self, listener):
        self.listeners.append(listener)
    def notify(self, key):
        for listener in self.listeners:
            listener.update(key)
    def main(self):
        print("Програма працює. Натисніть клавіши Ctrl та q для виходу")
        while True:
            key = keyboard.read_key()
            if keyboard.is_pressed("ctrl") and key == "q":
                print('Finished!')
                break
            self.notify(key)
            keyboard.read_event()

if __name__ == "__main__":
    spy = KeyboardSpy()
    spy.add_listener(KeyLogger())
    spy.add_listener(KeyFileLogger())
    spy.main()