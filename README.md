# Roman Numeral to Integer Converter 

This Python project converts Roman numerals into integers using a custom function. 

## Files Included

- `roman_converter.py`: The main Python file containing the `roman_to_int` function.
- `test_roman_converter.py`: Test file containing 4 unit tests for the converter.
- `README.md`: Project documentation.

---

##  How It Works

Roman numerals use additive and subtractive combinations. For example:
- `III` = 1 + 1 + 1 = 3
- `IV` = 5 - 1 = 4
- `MCMXCIV` = 1000 + (100 less than 1000) + (10 less than 100) + (1 less than 5) = 1994

The function handles both additive and subtractive notation.

---

## Test Cases (Explained)

Here are the test cases included in `test_roman_converter.py` and what each one checks:

| Test Name                     | Input       | Expected | What It Tests                                  |
|------------------------------|-------------|----------|------------------------------------------------|
| `test_three`                 | `"III"`     | `3`      | Simple additive case (1 + 1 + 1)               |
| `test_four`                  | `"IV"`      | `4`      | Subtractive logic (`I` before `V`)            |
| `test_fifty_eight`           | `"LVIII"`   | `58`     | Mix of larger symbols with additive logic     |
| `test_nineteen_ninety_four`  | `"MCMXCIV"` | `1994`   | Complex Roman numeral with both subtractive and additive notation |

---

##  Running the Tests

### Using `pytest` :
1. Make sure `pytest` is installed:
   ```bash
   pip install pytest
