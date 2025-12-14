import pytest
import os
from unittest.mock import patch, mock_open
from main_CodeDoc import review_code, document_functionality

def test_review_code_valid_directory_with_python_files(tmpdir):
    file1 = tmpdir.join("file1.py")
    file1.write("def func1():\n    pass\nclass Class1:\n    pass\n")
    file2 = tmpdir.join("file2.py")
    file2.write("def func2():\n    pass\n")
    result = review_code(str(tmpdir))
    assert len(result) == 2
    assert "Function: def func1():" in result[str(file1)]
    assert "Class: class Class1:" in result[str(file1)]
    assert "Function: def func2():" in result[str(file2)]

def test_review_code_valid_directory_no_python_files(tmpdir):
    file1 = tmpdir.join("file1.txt")
    file1.write("This is a text file.")
    result = review_code(str(tmpdir))
    assert result == {}

def test_review_code_invalid_path():
    result = review_code("/invalid/path")
    assert result == {"error": "Invalid or inaccessible path"}

def test_review_code_not_a_directory(tmpdir):
    file1 = tmpdir.join("file1.py")
    file1.write("def func1():\n    pass\n")
    result = review_code(str(file1))
    assert result == {"error": "Invalid or inaccessible path"}

def test_document_functionality_with_functions_and_classes():
    code = "def func1():\n    pass\nclass Class1:\n    pass\ndef func2():\n    pass\n"
    result = document_functionality(code)
    assert "Function: def func1():" in result
    assert "Class: class Class1:" in result
    assert "Function: def func2():" in result

def test_document_functionality_no_functions_or_classes():
    code = "print('Hello, world!')\n"
    result = document_functionality(code)
    assert result == ""

def test_document_functionality_empty_code():
    result = document_functionality("")
    assert result == ""