class UnitConverter:
    """Enhanced Unit Converter with multiple categories"""
    
    # Length conversions (to meters)
    LENGTH_UNITS = {
        "m": 1,
        "cm": 0.01,
        "km": 1000,
        "ft": 0.3048,
        "in": 0.0254,
        "yd": 0.9144,
        "mi": 1609.34,
    }
    
    # Weight conversions (to kilograms)
    WEIGHT_UNITS = {
        "kg": 1,
        "g": 0.001,
        "mg": 0.000001,
        "lb": 0.453592,
        "oz": 0.0283495,
        "ton": 1000,
    }
    
    @staticmethod
    def convert_length(value, from_unit, to_unit):
        """Convert length units"""
        if from_unit not in UnitConverter.LENGTH_UNITS or to_unit not in UnitConverter.LENGTH_UNITS:
            raise ValueError("Invalid unit")
        
        # Convert to meters first, then to target unit
        meters = value * UnitConverter.LENGTH_UNITS[from_unit]
        result = meters / UnitConverter.LENGTH_UNITS[to_unit]
        return result
    
    @staticmethod
    def convert_weight(value, from_unit, to_unit):
        """Convert weight units"""
        if from_unit not in UnitConverter.WEIGHT_UNITS or to_unit not in UnitConverter.WEIGHT_UNITS:
            raise ValueError("Invalid unit")
        
        # Convert to kg first, then to target unit
        kg = value * UnitConverter.WEIGHT_UNITS[from_unit]
        result = kg / UnitConverter.WEIGHT_UNITS[to_unit]
        return result
    
    @staticmethod
    def convert_temperature(value, from_unit, to_unit):
        """Convert temperature units"""
        # Convert to Celsius first
        if from_unit == "c":
            celsius = value
        elif from_unit == "f":
            celsius = (value - 32) * 5/9
        elif from_unit == "k":
            celsius = value - 273.15
        else:
            raise ValueError("Invalid unit")
        
        # Convert from Celsius to target
        if to_unit == "c":
            return celsius
        elif to_unit == "f":
            return celsius * 9/5 + 32
        elif to_unit == "k":
            return celsius + 273.15
        else:
            raise ValueError("Invalid unit")
