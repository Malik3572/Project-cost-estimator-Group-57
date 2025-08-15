import json

class FileHandler:
    @staticmethod
    def save_to_file(data, filename):
        try:
            with open(filename, 'w') as file:
                json.dump(data, file, indent=4)
            return True
        except Exception as e:
            return f"Error saving file: {e}"

    @staticmethod
    def load_from_file(filename):
        try:
            with open(filename, 'r') as file:
                return json.load(file)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            return []

