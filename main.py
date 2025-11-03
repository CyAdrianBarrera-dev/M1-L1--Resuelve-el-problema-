introduction = 'Hi, welcome to mini dictionary of modern words.'
print(introduction)

meme_dict = {
    'LOL': '"Laughing Out Loud". An answer to something funny.',
    'CRINGE': 'Awkward stuff.',
    'ROFL': 'A pranks answer.',
    'SHEESH': 'Little admiration or disapproval.',
    'CREEPY': 'Scary, frightening.',
    'AGGRO': 'Get angry.',
    'EZ': 'Abreviation of "easy" in a mocking way.',
    'NOOB': 'Rookie, skill issue.',
    'AFK': '"Away From Keyboard", offline player.',
    'GG': '"Good Game", clean match, congratulates the opponent.',
    'PVP': '"Player Versus Player", challenge a player.',
    'OMG': '"Oh My God"',
    'NGL': '"Not Gonna Lie"'
            }
for i in range(5):
    word = input('Type a modern word that you do not know the meaning (use capital letters):')
    if word in meme_dict.keys():
        print('¡Word found!')
        print('Meaning:', meme_dict[word])
    else:
        print('¡Word not found! Try another one.')
print('Thanks for participating')
