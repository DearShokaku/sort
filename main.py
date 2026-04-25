import tkinter as tk
from ui import SortVisualizerApp

def main():
    root = tk.Tk()
    app = SortVisualizerApp(root)
    app.run()

if __name__ == "__main__":
    main()
