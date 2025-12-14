def test_main():
    from main_funtoos import get_punchline
    assert get_punchline('cat') in ['Why did the cat sit on the computer? Because it wanted to keep an eye on the mouse!',
                                    'What do you call a pile of cats? A meowtain!']
    assert get_punchline('unknown') == 'Why don\'t scientists trust atoms? Because they make up everything!'

def test_app():
    from app_funtoos import st
    assert callable(st.text_input)
    assert callable(st.button)
    assert callable(st.write)