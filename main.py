from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
from kivy.lang import Builder
import os
import subprocess

# Set window size
Window.size = (800, 900)

class SettingsScreen(Screen):
    def on_enter(self):
        """Load current paths when entering settings screen"""
        self.load_paths()

    def load_paths(self):
        try:
            with open("file_paths/pythonPath.txt", "r") as f:
                self.ids.pythonPathField.text = f.read().strip()
            with open("file_paths/pythonKivyPath.txt", "r") as f:
                self.ids.pythonKivyPathField.text = f.read().strip()
            with open("file_paths/pythonTkinterPath.txt", "r") as f:
                self.ids.pythonTkinterPathField.text = f.read().strip()
            with open("file_paths/cppPath.txt", "r") as f:
                self.ids.cppPathField.text = f.read().strip()
            with open("file_paths/htmlPath.txt", "r") as f:
                self.ids.htmlPathField.text = f.read().strip()
            with open("file_paths/javaPath.txt", "r") as f:
                self.ids.javaPathField.text = f.read().strip()
        except Exception as e:
            self.ids.settingErrorLabel.text = f"Error loading paths: {e}"

    def apply_changes(self):
        try:
            with open("file_paths/pythonPath.txt", "w") as f:
                f.write(self.ids.pythonPathField.text)
            with open("file_paths/pythonKivyPath.txt", "w") as f:
                f.write(self.ids.pythonKivyPathField.text)
            with open("file_paths/pythonTkinterPath.txt", "w") as f:
                f.write(self.ids.pythonTkinterPathField.text)
            with open("file_paths/cppPath.txt", "w") as f:
                f.write(self.ids.cppPathField.text)
            with open("file_paths/htmlPath.txt", "w") as f:
                f.write(self.ids.htmlPathField.text)
            with open("file_paths/javaPath.txt", "w") as f:
                f.write(self.ids.javaPathField.text)
            
            self.ids.settingErrorLabel.text = "Settings Saved!"
            # Reload paths in App config if we were caching them
        except Exception as e:
            self.ids.settingErrorLabel.text = f"Error saving paths: {e}"

class FinishedScreen(Screen):
    def on_enter(self):
        app = App.get_running_app()
        self.ids.project_path_label.text = f"Path: {app.last_created_project_path}"

    def open_vscode(self):
        app = App.get_running_app()
        path = app.last_created_project_path
        if path and os.path.exists(path):
            try:
                subprocess.call(["code", path])
            except FileNotFoundError:
                 # Fallback if 'code' is not in PATH
                 os.system(f"open -a 'Visual Studio Code' '{path}'")
        else:
            print("Path does not exist")

class MainScreen(Screen):
    lang_choice = ""

    def set_language(self, language, value):
        if value:
            self.lang_choice = language
            print(f"Selected: {language}")
        elif self.lang_choice == language:
            self.lang_choice = ""

    def create_project(self):
        project_name = self.ids.projectNameId.text.strip()
        if not project_name:
            self.ids.errorLabel.text = "Please enter a project name!"
            return

        if not self.lang_choice:
            self.ids.errorLabel.text = "Please select a language!"
            return

        # Read paths fresh to ensure up-to-date
        paths = {}
        try:
            paths['python'] = open("file_paths/pythonPath.txt").read().strip()
            paths['python_kivy'] = open("file_paths/pythonKivyPath.txt").read().strip()
            paths['python_tkinter'] = open("file_paths/pythonTkinterPath.txt").read().strip()
            paths['cpp'] = open("file_paths/cppPath.txt").read().strip()
            paths['html'] = open("file_paths/htmlPath.txt").read().strip()
            paths['java'] = open("file_paths/javaPath.txt").read().strip()
        except FileNotFoundError:
             self.ids.errorLabel.text = "Error: Config files missing!"
             return

        parent_dir = paths.get(self.lang_choice)
        if not parent_dir:
            self.ids.errorLabel.text = f"Path not configured for {self.lang_choice}"
            return
            
        # Ensure parent directory exists
        if not os.path.exists(parent_dir):
            try:
                os.makedirs(parent_dir)
            except OSError as e:
                self.ids.errorLabel.text = f"Could not create parent dir: {e}"
                return

        full_path = os.path.join(parent_dir, project_name)

        if os.path.exists(full_path):
            self.ids.errorLabel.text = "Project folder already exists!"
            return

        try:
            os.mkdir(full_path)
            
            if self.lang_choice == "python":
                self._create_python(full_path)
            elif self.lang_choice == "python_kivy":
                self._create_kivy(full_path)
            elif self.lang_choice == "python_tkinter":
                self._create_tkinter(full_path)
            elif self.lang_choice == "cpp":
                self._create_cpp(full_path)
            elif self.lang_choice == "html":
                self._create_html(full_path)
            elif self.lang_choice == "java":
                self._create_java(full_path, project_name)

            # Store path for next screen
            App.get_running_app().last_created_project_path = full_path
            self.manager.current = "finished"
            self.ids.errorLabel.text = ""
            self.ids.projectNameId.text = ""

        except Exception as e:
            self.ids.errorLabel.text = f"Error creating project: {e}"
            print(e)
    
    def _read_template(self, filename):
        try:
            with open(f"txt_files/{filename}", "r") as f:
                return f.read()
        except FileNotFoundError:
            return ""

    def _create_python(self, path):
        with open(os.path.join(path, "main.py"), "w") as f:
            f.write("# Python Project\n\ndef main():\n    print('Hello World')\n\nif __name__ == '__main__':\n    main()")

    def _create_kivy(self, path):
        code = self._read_template("python_kivy_template.txt")
        kv_code = self._read_template("kivy_template.txt")
        
        with open(os.path.join(path, "main.py"), "w") as f:
            f.write(code if code else "from kivy.app import App\n\nclass MyApp(App):\n    pass\n\nMyApp().run()")
        with open(os.path.join(path, "style.kv"), "w") as f:
            f.write(kv_code)

    def _create_tkinter(self, path):
        code = self._read_template("python_tkinter_templeate.txt")
        with open(os.path.join(path, "main.py"), "w") as f:
            f.write(code)

    def _create_cpp(self, path):
        code = self._read_template("cpp_template.txt")
        with open(os.path.join(path, "main.cpp"), "w") as f:
            f.write(code)

    def _create_html(self, path):
        html = self._read_template("html_template.txt")
        css = self._read_template("css_template.txt")
        js = self._read_template("js_template.txt")

        with open(os.path.join(path, "index.html"), "w") as f:
            f.write(html)
        with open(os.path.join(path, "style.css"), "w") as f:
            f.write(css)
        with open(os.path.join(path, "script.js"), "w") as f:
            f.write(js)

    def _create_java(self, path, project_name):
        code = self._read_template("java_template.txt")
        with open(os.path.join(path, "Main.java"), "w") as f:
            # Simple replacement if Main is hardcoded
            f.write(code)

class Project_Maker(App):
    last_created_project_path = ""

    def build(self):
        Builder.load_file('style.kv')
        sm = ScreenManager()
        sm.add_widget(MainScreen(name="main"))
        sm.add_widget(SettingsScreen(name="settings"))
        sm.add_widget(FinishedScreen(name="finished"))
        return sm

if __name__ == "__main__":
    Project_Maker().run()