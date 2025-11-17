class Questions:
    def __init__(self):
        print("Welcome to question bank")
    def questions(self):
        questions_db = {
    "Is Python an object-oriented language? (Yes/No)": "Yes",
    "Is Python case-sensitive? (Yes/No)": "Yes",
    "Which keyword is used to define a function?": "def",
    "Which keyword is used to define a class?": "class",
    "Which built-in type is mutable: list or tuple?": "list",
    "Which built-in type is immutable: list or tuple?": "tuple",
    "What is the name of the Python package manager?": "pip",
    "What is the file extension for a Python source file?": "py",
    "Which data structure uses key-value pairs?": "Dictionary",
    "What is the name of the constructor method in a class?": "__init__",
    "Which keyword is used to exit a loop prematurely?": "break",
    "Which keyword skips the current iteration of a loop?": "continue",
    "What is the null placeholder operation keyword?": "pass",
    "What keyword is used to generate a value from a generator?": "yield",
    "What keyword is used to return a value from a function?": "return",
    "What data type stores a sequence of unique elements?": "set",
    "What data type stores ordered, changeable elements in square brackets?": "list",
    "What data type stores ordered, unchangeable elements in parentheses?": "tuple",
    "What operator checks for value equality? (Symbol)": "==",
    "What operator checks for object identity in memory? (Symbol)": "is",
    "What is the name of the coding style guide for Python?": "PEP8",
    "Does Python support multiple inheritance? (Yes/No)": "Yes",
    "Which operator performs floor division? (Symbol)": "//",
    "What is the name of the lock that prevents true multithreading in CPython?": "GIL",
    "What are anonymous functions called?": "Lambda",
    "What is the first argument to an instance method conventionally called?": "self",
    "What is the first argument to a class method conventionally called?": "cls",
    "What feature modifies function behavior without changing source code?": "Decorators",
    "What process converts a Python object into a byte stream (file)?": "Pickling",
    "What process converts a byte stream back into a Python object?": "Unpickling",
    "Which statement ensures resources (like files) are closed automatically?": "with",
    "What function is used to get the length of an object?": "len",
    "What function is used to get the type of an object?": "type",
    "Which statement is used to catch errors?": "try",
    "Which statement defines a code block that always executes regardless of errors?": "finally",
    "What kind of typing does Python use: static or dynamic?": "dynamic",
    "What is the name for variables bundled with methods inside a class?": "Attributes",
    "What programming paradigm is Python primarily?": "ObjectOriented",
    "What built-in function applies a function to all items in an iterable?": "map",
    "What concept is achieved using `*args` in a function definition?": "Variadic",
    "What is the name for dynamically modifying code at runtime?": "MonkeyPatching",
    "What does `[::-1]` syntax do to a sequence?": "Reverse",
    "What does an `import` statement do?": "Load",
    "What is a single Python file containing code called?": "Module",
    "What is a directory of modules called?": "Package",
    "What does the `None` keyword represent?": "Null",
    "Is a string mutable or immutable?": "Immutable",
    "Is a dictionary mutable or immutable?": "Mutable",
    "What does the `del` keyword do?": "Delete",
    "What function is used to print output to the console?": "print"
}

            
        return questions_db
questions = Questions()
    