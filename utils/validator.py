class Validator:
    @staticmethod
    def validate_positive_number(value):
        try:
            number = float(value)
            return number > 0
        except ValueError:
            return False

    @staticmethod
    def validate_non_empty_string(value):
        return bool(value.strip())
