from exceptions import InvalidMarkError, check_invalid_mark

# Invalid mark error check 
def validate_mark(mark):
    try:
        check_invalid_mark(mark)
        return True
    except InvalidMarkError:
        return False

if __name__ == "__main__":
    print(validate_mark(85))    # True
    print(validate_mark(120))   # False
    print(validate_mark(-5))    # False
    print(validate_mark("abc")) # False


# Invalid name error check 
def validate_name(name):
    if not isinstance(name, str) or not name.strip():
        return False
    return True
