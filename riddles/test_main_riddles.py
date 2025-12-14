import pytest
from unittest.mock import patch
from main_riddles import configure_app, main

@pytest.fixture
def mock_streamlit():
    with patch('main_riddles.st') as mock_st:
        yield mock_st

@pytest.fixture
def mock_app_main():
    with patch('main_riddles.app_main') as mock_main:
        yield mock_main

def test_configure_app(mock_streamlit):
    configure_app()
    mock_streamlit.set_page_config.assert_called_once_with(page_title="Riddle Game", layout="centered")

def test_main(mock_streamlit, mock_app_main):
    main()
    mock_streamlit.set_page_config.assert_called_once_with(page_title="Riddle Game", layout="centered")
    mock_app_main.assert_called_once()

def test_main_exception_handling(mock_streamlit, mock_app_main):
    mock_app_main.side_effect = Exception("Test Exception")
    with pytest.raises(Exception, match="Test Exception"):
        main()
    mock_streamlit.set_page_config.assert_called_once_with(page_title="Riddle Game", layout="centered")