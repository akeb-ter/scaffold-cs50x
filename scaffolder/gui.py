import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from .cli import data, scaffold

def launch_gui():
    root = tk.Tk()
    root.title("Project Scaffolder")
    root.resizable(False, False)

    frame = ttk.Frame(root, padding=16)
    frame.grid(row=0, column=0, sticky="nsew")

    languages = [k for k in data if not k.startswith("_")]

    # variable states for widgets
    lang_var = tk.StringVar(value=languages[0])
    preset_var = tk.StringVar()
    desc_var = tk.StringVar()
    name_var = tk.StringVar(value="project")
    dir_var = tk.StringVar(value=os.getcwd())
    setup_var = tk.BooleanVar(value=False)

    # lang dropdown
    ttk.Label(frame, text="Language:").grid(row=0, column=0, sticky="w", pady=4)
    lang_box = ttk.Combobox(frame, textvariable=lang_var, values=languages, state="readonly", width=28)
    lang_box.grid(row=0, column=1, columnspan=2, sticky="ew", pady=4, padx=(8, 0))

    # preset dropdown
    ttk.Label(frame, text="Preset:").grid(row=1, column=0, sticky="w", pady=4)
    preset_box = ttk.Combobox(frame, textvariable=preset_var, state="readonly", width=28)
    preset_box.grid(row=1, column=1, columnspan=2, sticky="ew", pady=4, padx=(8, 0))

    # preset desc
    ttk.Label(frame, textvariable=desc_var, foreground="gray").grid(row=2, column=1, columnspan=2, sticky="w", padx=(8, 0), pady=(0, 6))

    # project name
    ttk.Label(frame, text="Project Name:").grid(row=3, column=0, sticky="w", pady=4)
    ttk.Entry(frame, textvariable=name_var, width=30).grid(row=3, column=1, columnspan=2, sticky="ew", pady=4, padx=(8, 0))

    # dir and browse button
    ttk.Label(frame, text="Directory:").grid(row=4, column=0, sticky="w", pady=4)
    ttk.Entry(frame, textvariable=dir_var, width=24).grid(row=4, column=1, sticky="ew", pady=4, padx=(8, 4))

    def browse_dir():
        chosen = filedialog.askdirectory(initialdir=dir_var.get() or os.getcwd())
        if chosen:
            dir_var.set(chosen)

    ttk.Button(frame, text="Browse...", command=browse_dir).grid(row=4, column=2, pady=4)

    # setup checkbox
    ttk.Checkbutton(frame, text="Run setup command automatically", variable=setup_var).grid(row=5, column=1, columnspan=2, sticky="w", padx=(8, 0), pady=6)

    #update desc and preset from the selected values

    def update_description(*_args):
        presets = data.get(lang_var.get(), [])
        match = next((p for p in presets if p["preset"] == preset_var.get()), None)
        desc_var.set(match["description"] if match else "")

    def update_presets(*_args):
        presets = [p["preset"] for p in data.get(lang_var.get(), [])]
        preset_box["values"] = presets
        if presets:
            preset_var.set(presets[0])
        update_description()

    lang_box.bind("<<ComboboxSelected>>", update_presets)
    preset_box.bind("<<ComboboxSelected>>", update_description)
    update_presets() # populate initial presets

    # create button
    def on_create():
        name = name_var.get().strip()
        target_dir = dir_var.get().strip() or os.getcwd()
        if not name:
            messagebox.showwarning("Missing Name", "Provide a project name.")
            return

        try:
            scaffold(
                lang=lang_var.get(),
                preset=preset_var.get(),
                name=name,
                dir=target_dir,
                run_setup=setup_var.get(),
            )
            created_path = os.path.join(target_dir, name)
            messagebox.showinfo("Success", f"Created project at:\n{created_path}")
        except (ValueError, subprocess.CalledProcessError, OSError) as exc:
            messagebox.showerror("Erorr", str(exc))

    ttk.Button(frame, text="Create Project", command=on_create).grid(row=6, column=0, columnspan=3, pady=(10, 0), sticky="ew")

    root.mainloop()

if __name__ == "__main__":
    launch_gui()