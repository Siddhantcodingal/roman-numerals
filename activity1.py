class RomanNumeralConverter:
    
    

    def __init__(self, number: int):
        """Initializes the converter with a specific integer."""
        self.number = number

    @property
    def number(self) -> int:
        """Getter for the number."""
        return self._number

    @number.setter
    def number(self, value: int):
        """Setter for the number with validation logic."""
        if not isinstance(value, int):
            raise TypeError("Value must be an integer.")
        if not (0 < value < 4000):
            raise ValueError("Roman numerals traditionally only support numbers between 1 and 3999.")
        self._number = value

    def to_roman(self) -> str:
        """Converts the internal integer value to a Roman numeral string."""
        
        roman_mapping = [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
            (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
            (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')]
        
        remainder = self._number
        roman_numeral = []
        
        for value, symbol in roman_mapping:
            
            count = remainder // value
            if count > 0:
                roman_numeral.append(symbol * count)
                remainder %= value
            
            
            if remainder == 0:
                break
                
        return "".join(roman_numeral)

    def __str__(self) -> str:
        """String representation of the object."""
        return f"{self._number} as a Roman numeral is {self.to_roman()}"
if __name__ == "__main__":
    converter = RomanNumeralConverter(1994)
    
    # Access the conversion method
    print(f"Original Number: {converter.number}")
    print(f"Roman Numeral:   {converter.to_roman()}")
    print(converter)  
    
    print("-" * 30)
    
    converter.number = 354
    print(f"Updated Number:  {converter.number}")
    print(f"Roman Numeral:   {converter.to_roman()}")
