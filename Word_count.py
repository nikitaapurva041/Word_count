import tkinter as tk
from tkinter import filedialog, messagebox
from collections import Counter
import string

# 🎨 Color Theme (Premium Look)
BG_COLOR = "#1e1e2f"        # dark background
FRAME_COLOR = "#2b2b3c"     # card background
ACCENT_COLOR = "#4CAF50"    # green button
TEXT_COLOR = "#ffffff"

# 🔹 Main analysis function
def analyze_text(file_path=input("C:\\Users\\VISHAL\\Documents\\d1.txt")):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()

        char_count = len(text)
        line_count = len(text.split('\n'))

        cleaned_text = text.lower()
        cleaned_text = cleaned_text.translate(str.maketrans('', '', string.punctuation))

        words = cleaned_text.split()
        word_count = len(words)

        word_freq = Counter(words)
        most_common_words = word_freq.most_common(10)

        # Show result in text box
        result_box.delete(1.0, tk.END)
        result_box.insert(tk.END, "📊 TEXT ANALYSIS REPORT\n")
        result_box.insert(tk.END, "-" * 30 + "\n")
        result_box.insert(tk.END, f"Total Characters : {char_count}\n")
        result_box.insert(tk.END, f"Total Lines      : {line_count}\n")
        result_box.insert(tk.END, f"Total Words      : {word_count}\n\n")

        result_box.insert(tk.END, "🔥 Top 10 Most Common Words:\n")
        for word, count in most_common_words:
            result_box.insert(tk.END, f"{word} : {count}\n")

    except FileNotFoundError:
        messagebox.showerror("Error", "File not found!")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# 🔹 Open file dialog
def browse_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if file_path:
        entry_path.delete(0, tk.END)
        entry_path.insert(0, file_path)


# 🔹 Run analysis
def run_analysis():
    file_path = entry_path.get()
    if not file_path:
        messagebox.showwarning("Warning", "Please select a file!")
        return
    analyze_text(file_path)


# 🔹 GUI Window
root = tk.Tk()
root.title("Word Count Tool")
root.geometry("600x500")
root.configure(bg=BG_COLOR)


# 🔹 Main Frame (card style)
frame = tk.Frame(root, bg=FRAME_COLOR, bd=0)
frame.pack(pady=20, padx=20, fill="both", expand=True)

# 🔹 Title
tk.Label(frame, text="📊 Word Count Tool",
         bg=FRAME_COLOR, fg=TEXT_COLOR,
         font=("Segoe UI", 16, "bold")).pack(pady=10)

# 🔹 File path input
tk.Label(frame, text="Select File:",
         bg=FRAME_COLOR, fg=TEXT_COLOR,
         font=("Segoe UI", 11)).pack(pady=5)

entry_path = tk.Entry(frame, width=50,
                      bg="#3a3a4f", fg="white",
                      insertbackground="white",
                      relief="flat")
entry_path.pack(pady=5, ipady=5)

# 🔹 Buttons
tk.Button(frame, text="Browse", command=browse_file,
          bg="#5c5cff", fg="white",
          relief="flat", padx=10, pady=5).pack(pady=5)

tk.Button(frame, text="Analyze", command=run_analysis,
          bg=ACCENT_COLOR, fg="white",
          relief="flat", padx=15, pady=6).pack(pady=10)

#tk.Button(root, text="Browse", command=browse_file).pack(pady=5)

#  Analyze button
#tk.Button(root, text="Analyze", command=run_analysis, bg="green", fg="white").pack(pady=10)

#  Result box
result_box = tk.Text(frame, height=18, width=70,
                     bg="#111122", fg="white",
                     insertbackground="white",
                     relief="flat")
result_box.pack(pady=10)

# 🔹 Run app
root.mainloop()