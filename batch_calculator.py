"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    # Check if inputs can be converted into integer values
    try:
        a_text = int(a_text)
        b_text = int(b_text)
        if abs(a_text) > 1000 or abs(b_text) > 1000:
            raise ValueError("Integer value out of range")
        operation = operation.strip() # Strip white spaces
        if operation == "add":
            # Get result of addition and return the appropiate tuple
            return ("OK",add(a_text,b_text),"")
        elif operation == "subtract":
            # Get result of subtraction and return the appropiate tuple
            return ("OK",subtract(a_text,b_text),"")
        elif operation == "multiply":
            # Get result of multiplication and return the appropiate tuple
            return ("OK",multiply(a_text,b_text),"")
        elif operation == "divide":
            if b_text == 0:
                # Can not divide by zero return ERROR            
                return ("ERROR","","DIVISION_BY_ZERO")
            # Get result of division and return the appropiate tuple
            return ("OK",divide(a_text,b_text),"")
        else:
            # Unknown operation return ERROR
            return ("ERROR","","UNKNOWN_OPERATION")
    except ValueError:
        # Expecting ValueError exception
        return ("ERROR","","INVALID_NUMBER")
    except:
        # Code has issues
        return (False,False,False)
