# Project Maker

A Kivy-based application to automate the creation of new programming projects.

## Features

- **Multi-Language Support**: Create templates for Python, Python Kivy, Python Tkinter, C++, HTML/CSS/JS, and Java.
- **Modern UI**: Sleek dark mode interface with neon accents.
- **Customizable Paths**: Configure where your projects are saved for each language.
- **VS Code Integration**: Open your newly created project in Visual Studio Code with a single click.

## Installation

1.  **Dependencies**: Ensure you have Python installed. Install Kivy:
    ```sh
    pip install kivy
    ```
2.  **Clone/Download**: Get this repository.

## Usage

1.  Run the application:
    ```sh
    python3 main.py
    ```
2.  **Configuration**: Click on "Settings" to configure your default save paths for each language (e.g., `/Users/yourname/Documents/Python_Projects/`).
3.  **Create Project**:
    - Enter a project name.
    - Select a language.
    - Click "CREATE PROJECT".
4.  **Next Steps**:
    - Click "Open in VS Code" to start coding immediately.
    - Or "Create Another" to build more skeletons.

## Application Structure

- `main.py`: Core logic and entry point.
- `style.kv`: UI layout and styling definition.
- `file_paths/`: Stores user configuration (project paths).
- `txt_files/`: Contains code templates for different languages.

## Author

Andrei Plesa
