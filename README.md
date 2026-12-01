# YOUR PROJECT TITLE

## Video Demo: `https://youtu.be/PcO16zvvMBU`

## Description

**Project Scaffolder** is a Python CLI and Tkinter desktop tool that generates starting project structures across multiple programming languages from a single JSON (`boilerplate.json`).

## Features

- There are 8 available languages with 3 presets each:
  - **C, C++:** `basic`, `cli`, `project`
  - **Python, JavaScript, TypeScript, Java, Go, Rust:** `basic`, `cli`, `web`
- Can be used in the terminal or via GUI by executing `scaffold --gui` / `scaffold-gui` in the terminal.
- Automatically replaces `{{project_name}}` inside the generated files.
- Can run auto-setup with the `--setup` flag.
- Refuses to overwrite a non-empty target directory unless `--force` is used.

## Installation

1. Clone the repo and enter the project folder:

   ```bash
   git clone https://github.com/akeb-ter/scaffold-cs50x
   cd cs50x-final
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows (Git Bash): source .venv/Scripts/activate
   # Windows (PowerShell): .venv\Scripts\Activate.ps1
   # macOS/Linux: source .venv/bin/activate
   ```

3. Install the package in editable mode using `setuptools`:

   ```bash
   pip install -e .
   ```

## Usage

### CLI

List all available languages and presets:

```bash
scaffold --list
```

Create a new project:

```bash
scaffold -l python -p web -n my_app
```

Create a project in a specific parent directory and run its setup command automatically:

```bash
scaffold -l javascript -p web -n my_site -d ./projects --setup
```

Overwrite an existing non-empty project directory:

```bash
scaffold -l c -p project -n my_c_app --force
```

### CLI Options

| Flag | Long Flag | Description |
| --- | --- | --- |
| `-l` | `--lang` | Target programming language |
| `-p` | `--preset` | Template preset (`basic`, `cli`, `web`, or `project`) |
| `-n` | `--name` | Project name and folder name (default: `project`) |
| `-d` | `--dir` | Parent directory to create the project in (default: current directory) |
| | `--setup` | Automatically run the template's setup command |
| | `--list` | List all available languages and presets |
| `-f` | `--force` | Allow overwriting files in a non-empty target directory |
| | `--gui` | Launch the Tkinter graphical interface |

### GUI

Launch the desktop interface using either command:

```bash
scaffold --gui
# or
scaffold-gui
```
## How It Works
When a user launches `scaffold` on the terminal or clicks **Create Project** in the GUI, both interfaces goes to the same `scaffold()` pipeline. First, the program loads the template from `boilerplate.json` relative to the package directory, ignoring metadata keys that is prefixed with an underscore (`_comment`). It validates that the user's preferred language and preset exist, checks if the target directory already exists and contains files (aborted unless `--force` is enabled), and creates the project folder.

THen it makes the source file defined on the template, replacing `{{project_name}}` with the user's preferred project name. If the template includes a `makefile` string or an `extra_files` list, those sub directories and files are created with normalized LF (`\n`) line endings so generated `Makefile`s and scripts behave consistently accross differents OS. Finally if `--setup` is requested and the template has a setup command, `scaffold()` replaces `{{project_name}}` into the command and runs it into the new project directory via `subprocess.run()`, then prints the `setup`, `build`, and `run` commands for quick reference.

## Project Files
- `scaffolder/__init__.py`: Makes `scaffolder` as an importable Python package so `setuptools` can discover it adn modules inside it then imports them cleanly.

- `scaffolder/boilerplate.json`: A structured JSON catalog I made with Gemini, containing 24 templates across 8 languages (`c, cpp, python, javascript, typescript, java, go, rust`), with 3 presets per language. 

- `scaffolder/cli.py`: The main core and CLI. It resolves `JSON_PATH` and loads `boilerplate.json` into `data`. It defines the following functions:
    - `scaffold()`: directory creation -> overwrite protection -> rendering of template -> file generation -> optional setup execution.
    - `list_templates()`: formatting all languages and presets for `--list`.
    - `main()`: parses CLI flags with `argparse`, launches the GUI if `--gui` is passed.
- `scaffolder/gui.py`: The tkinter desktop interface (`launch_gui()`). Imports `data` and `scaffold` directly from `cli.py` and builds a `ttk` form with `Language` and `Preset` comboboxes, live description label synced via `<<ComboboxSelected>>` event bindings, a project name text fielf, a directory input with native `fielddialog.askdirectory()` picker, a checkbox for running setup, and `messagebox` popups for success and error feedback.
- `setup.py`: The `setuptools` packaging script that makes the repo into an installable Python package. Uses `find_packages()` to include `scaffolder`, `package_data` with `include_package_data=True` to ensure `boilerplate.json` is bundled alongside Python modules, and `entry_points` to register `scaffold` and `scaffold-gui` globally in the active environment.
- `README.md`: Project documentation.

## Design Choices
- `boilerplate.json` over hardcoded strings: makes template data seperate from python logic, with simple `{{project_name}}` replacement.
- shared `scaffold()` core for both `cli.py` and `gui.py` for reusing the same function to avoid duplicate validation.
- `setuptools`: enables `scaffold` and `scaffold-gui` globally via `pip install -e .` without importing issues.
- `--force` and `--setup` flags: to prevent accidental overwrites and unwanted shell commands
- `ttk` built-in to avoid using external GUI dependencies.

And this is, my CS50x final project. 
Thank you Harvard University.