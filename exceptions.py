
# Custom exception for Mark
class InvalidMarkError(ValueError):
    pass

def check_invalid_mark(mark):
    if not isinstance(mark, int) or mark < 0 or mark > 100:
        raise InvalidMarkError("Mark invalid!")
    return True

if __name__ == "__main__":
    try:
        check_invalid_mark(85)
        print("Valid mark")
    except InvalidMarkError as error:
        print(error)


# Custom exception for Student
class StudentNotFoundError(LookupError):
    pass
