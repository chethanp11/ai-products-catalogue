import pytest
from main_SchoolAura import SchoolERP

@pytest.fixture
def school_erp():
    return SchoolERP()

def test_authenticate_valid_teacher(school_erp):
    assert school_erp.authenticate('teacher', 'teacher1', 'teach123') == True

def test_authenticate_valid_student(school_erp):
    assert school_erp.authenticate('student', 'student1', 'stud123') == True

def test_authenticate_valid_admin(school_erp):
    assert school_erp.authenticate('admin', 'admin1', 'admin123') == True

def test_authenticate_invalid_role(school_erp):
    assert school_erp.authenticate('invalid_role', 'teacher1', 'teach123') == False

def test_authenticate_invalid_user_id(school_erp):
    assert school_erp.authenticate('teacher', 'invalid_user', 'teach123') == False

def test_authenticate_invalid_password(school_erp):
    assert school_erp.authenticate('teacher', 'teacher1', 'wrongpass') == False

def test_authenticate_empty_role(school_erp):
    assert school_erp.authenticate('', 'teacher1', 'teach123') == False

def test_authenticate_empty_user_id(school_erp):
    assert school_erp.authenticate('teacher', '', 'teach123') == False

def test_authenticate_empty_password(school_erp):
    assert school_erp.authenticate('teacher', 'teacher1', '') == False

def test_authenticate_none_role(school_erp):
    assert school_erp.authenticate(None, 'teacher1', 'teach123') == False

def test_authenticate_none_user_id(school_erp):
    assert school_erp.authenticate('teacher', None, 'teach123') == False

def test_authenticate_none_password(school_erp):
    assert school_erp.authenticate('teacher', 'teacher1', None) == False