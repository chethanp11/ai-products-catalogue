import random

def get_punchline(word):
    punchlines = {
        'cat': ['Why did the cat sit on the computer? Because it wanted to keep an eye on the mouse!',
                'What do you call a pile of cats? A meowtain!'],
        'dog': ['Why did the dog sit in the shade? Because it didn\'t want to be a hot dog!',
                'What do you call a cold dog? A chili dog!']
    }
    default_message = 'Why don\'t scientists trust atoms? Because they make up everything!'
    if word in punchlines:
        return random.choice(punchlines[word])
    return default_message