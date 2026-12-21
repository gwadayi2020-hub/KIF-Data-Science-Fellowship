import importlib


def show_error(label, operation):
    try:
        operation()
    except Exception as error:
        print(f"{label}: {type(error).__name__}: {error}")


show_error("Syntax error", lambda: compile("if True print('hello')", "<example>", "exec"))
show_error("Name error", lambda: undefined_variable)
show_error("Index error", lambda: [1, 2, 3][5])
show_error("Module not found", lambda: importlib.import_module("module_that_does_not_exist"))
show_error("Attribute error", lambda: "hello".not_a_method())
show_error("Key error", lambda: {"name": "Alex"}["age"])
show_error("Type error", lambda: "age" + 10)
show_error("Import error", lambda: exec("from math import function_that_does_not_exist"))
show_error("Value error", lambda: int("not a number"))
show_error("Zero division error", lambda: 10 / 0)
show_error("File not found", lambda: open("file_that_does_not_exist.txt"))
show_error("Assertion error", lambda: exec("assert 1 == 2"))