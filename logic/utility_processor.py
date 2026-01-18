import zipfile
import os

class UtilityProcessor:
    @staticmethod
    def create_zip(folder_path, output_zip):
        try:
            with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for root, dirs, files in os.walk(folder_path):
                    for file in files:
                        zipf.write(os.path.join(root, file), 
                                   os.path.relpath(os.path.join(root, file), 
                                                   os.path.join(folder_path, '..')))
            return True, "Archive created successfully."
        except Exception as e:
            return False, str(e)

    @staticmethod
    def extract_zip(zip_path, extract_path):
        try:
            with zipfile.ZipFile(zip_path, 'r') as zipf:
                zipf.extractall(extract_path)
            return True, "Archive extracted successfully."
        except Exception as e:
            return False, str(e)

class UnitConverter:
    @staticmethod
    def convert_length(value, from_unit, to_unit):
        factors = {'m': 1, 'cm': 0.01, 'mm': 0.001, 'km': 1000, 'inch': 0.0254, 'ft': 0.3048}
        return value * factors[from_unit] / factors[to_unit]

    @staticmethod
    def convert_weight(value, from_unit, to_unit):
        factors = {'kg': 1, 'g': 0.001, 'mg': 0.000001, 'lb': 0.453592, 'oz': 0.0283495}
        return value * factors[from_unit] / factors[to_unit]

    @staticmethod
    def convert_temp(value, from_unit, to_unit):
        if from_unit == 'C':
            return value * 9/5 + 32 if to_unit == 'F' else value + 273.15
        if from_unit == 'F':
            return (value - 32) * 5/9 if to_unit == 'C' else (value - 32) * 5/9 + 273.15
        if from_unit == 'K':
            return value - 273.15 if to_unit == 'C' else (value - 273.15) * 9/5 + 32
        return value
