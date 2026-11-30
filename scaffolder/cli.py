import argparse
import os
import subprocess
import json


# acessing the boilerplate.json
JSON_PATH = os.path.join(os.path.dirname(__file__), "boilerplate.json")
with open(JSON_PATH, "r", encoding="utf-8") as file:
    data = json.load(file)

# dynamic function for making the scaffold
def scaffold(lang, preset, name="project", dir=None, run_setup=False, force=False):
    project_name = name
    project_dir = dir or os.getcwd()
    root_path = os.path.join(project_dir, project_name)

    if os.path.exists(root_path) and os.listdir(root_path) and not force:
        raise ValueError(
            f"Target dir already exists and not empty: {root_path} (use --force to overwrite)"
        )

    os.makedirs(root_path, exist_ok=True)

    # looking up for preset if valid
    if lang.startswith("_") or lang not in data:
        raise ValueError(f"Unsupported language: {lang}")

    template = next((p for p in data[lang] if p["preset"] == preset), None)

    if template is None:
        raise ValueError(f"Unsupported preset: {preset} for {lang}")

    # creating the main files
    main_path = os.path.join(root_path, template["filename"])
    os.makedirs(os.path.dirname(main_path), exist_ok=True)

    with open(main_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(template["code"].replace("{{project_name}}", project_name))

    if template.get("makefile"):
        makefile_path = os.path.join(root_path, "Makefile")
        with open(makefile_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(template["makefile"].replace("{{project_name}}", project_name))


    # check for extra files
    if template.get("extra_files"):
        for extra in template["extra_files"]:
            target_dir = (
                os.path.join(root_path, extra["dir"])
                if extra["dir"]
                else root_path
            )
            os.makedirs(target_dir, exist_ok=True)

            file_path = os.path.join(target_dir, extra["filename"])
            with open(file_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(extra["content"].replace("{{project_name}}", project_name))

    commands = template.get("commands", {})
    setup_cmd = commands.get("setup")

    if run_setup and setup_cmd:
        setup_cmd = setup_cmd.replace("{{project_name}}", project_name)
        print(f"Running setup: {setup_cmd}")
        subprocess.run(setup_cmd, cwd=root_path, shell=True, check=True)

    print(f"\nCreated {lang} ({preset}) project at: {root_path}")
    for step in ("setup", "build", "run"):
        cmd = commands.get(step)
        if cmd:
            cmd = cmd.replace("{{project_name}}", project_name)
            print(f"    {step}: {cmd}")

def list_templates():
    for lang, presets in data.items():
        if lang.startswith("_"):
            continue
        print(f"{lang}:")
        for item in presets:
            print(f"    - {item['preset']}: {item['description']}")

def main():
    languages = [k for k in data if not k.startswith("_")]
    parser = argparse.ArgumentParser(description="Scaffold a starter project")
    parser.add_argument("--gui", action="store_true", help="Launch the graphical interface")
    parser.add_argument("-l", "--lang", choices=languages, help="Programming language")
    parser.add_argument("-p", "--preset", help="Preset name (e.g. basic, cli, web, project)")
    parser.add_argument("-n", "--name", default="project", help="Project name")
    parser.add_argument("-d", "--dir", default=None, help="Target parent directory")
    parser.add_argument("--setup", action="store_true", help="Run setup command automatically")
    parser.add_argument("--list", action="store_true", help="List available languages and presets")
    parser.add_argument("-f", "--force", action="store_true", help="Overwrite existing files in the target directory")

    args = parser.parse_args()

    if args.gui:
        from .gui import launch_gui
        launch_gui()
        return

    if args.list:
        list_templates()
        return

    if not args.lang or not args.preset:
        parser.error("--lang and --preset are required unless using --list")

    try:
        scaffold(args.lang, args.preset, name=args.name, dir=args.dir, run_setup=args.setup, force=args.force)
    except (ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()