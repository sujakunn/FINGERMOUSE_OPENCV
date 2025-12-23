import tkinter as tk

class ControlGUI:
    def __init__(self, controller):
        self.controller = controller
        self.root = tk.Tk()
        self.root.title("AI Virtual Mouse")

        self.status = tk.Label(self.root, text="OFF", fg="red")
        self.status.pack()

        tk.Button(self.root, text="ON", command=self.enable).pack()
        tk.Button(self.root, text="OFF", command=self.disable).pack()
        tk.Button(self.root, text="EXIT", command=self.root.quit).pack()

    def enable(self):
        self.controller.active = True
        self.status.config(text="ON", fg="green")

    def disable(self):
        self.controller.active = False
        self.status.config(text="OFF", fg="red")

    def run(self):
        self.root.mainloop()
