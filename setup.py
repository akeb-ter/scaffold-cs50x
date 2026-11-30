from setuptools import setup, find_packages

setup(
    name="scaffolder",
    version="0.1.0",
    description="CLI tool to scaffold starter projects",
    packages=find_packages(),
    # ensures that boilerplate.json is bundled when the package is installed
    package_data={
        "scaffolder": ["boilerplate.json"],
    },
    include_package_data=True,
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "scaffold=scaffolder.cli:main",
        ],
        "gui_scripts": [
            "scaffold-gui=scaffolder.gui:launch_gui",
        ]
    },
)