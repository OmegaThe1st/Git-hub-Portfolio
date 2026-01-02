# 10 Questions Game

Genres = [
'Indian Food',
'Characters',
'Family',    
]

Answers = {
    '1':'Chicken Curry',
    '2':'Trixie',
    '3':'Mary John Kothapally'
}


ind_hints = {
    '1':'This food is savory',
    '2':'This food is delicious',
    '3':'This food can kill you',
    '4':'This food can kill you if you don\'t cook it',
    '5':'This food is funny, sometimes',
    '6':'This food is enjoyed by all',
    '7':'This food can appear orange or brown',
    '8':'This food is a recurring joke',
    '9':'This food is on a pokemon card, sort off...',
    '10':'Yes, Mommy makes this food',
}

char_hints = {
    '1':'This character is funny',
    '2':'This charcter is annoying, most of the time',
    '3':'This character does magic tricks, even though it has magic already',
    '4':'This character is best friends with the main character\'s student',
    '5':'No, Daddy would not be able to guess this character',
    '6':'This character is from a show we watched',
    '7':'The character is not human',
    '8':'The character is from MLP',
    '9':'The character\' name is similar to her personality',
    '10':'This is tricky',
}

family_hints = {
    '1':'We have met this person before',
    '2':'This person has come to church with us before',
    '3':'This person is educated',
    '4':'This person is a female',
    '5':'This person is known by a large part of our family',
    '6':'This person is close to us',
    '7':'This person is related to Daddy',
    '8':'This person has two different names',
    '9':'This person has 5 different names',
    '10':'We call this person frequently',
}


def select_genre(genres):
    
    while True:
        selected_genre = input('Enter # of genre you wish to select: ')

        while True:
         if not selected_genre.isdigit():
            print('Select a number')
            selected_genre = input('Enter # of genre you wish to select: ')
         else:
            break
    
        selected_genre = int(selected_genre)
    
        if selected_genre <= len(Genres) and selected_genre > 0:
            return selected_genre - 1
            break
        else: print('Select an appropriate number')

def list_genres(genres):
   for index, genre in enumerate(genres):
        print(f'#{index + 1} {genre}')

def generate_hints(table, answers, index_of_selected_genre):

    answer = answers[str(index_of_selected_genre + 1)]
    print(answer)

    for i, hint in enumerate(table):
        
        print('-----------------------')
        print(f'#{i+1} {table[str(i+1)]}')
        print('-----------------------')
    
        guess = input('Enter guess: ').lower()

        if guess == answer.lower():
            print('Congrats, you win!')
            break
        else:
            continue

def replay_game():
    while True:
        play_again = input('Play again?: ').strip().lower()

        if play_again == 'yes':
            return True
        elif play_again == 'no':
            return False
        else: 
            print('Enter \"Yes\" or \"No\"')

def main_game(index_genre, selected_genre, answer):
    
    # answer = Answers[str(index_genre + 1)]

    if selected_genre == 'Indian Food':
        generate_hints(ind_hints, Answers, index_of_selected_genre)
    elif selected_genre == 'Characters':
        generate_hints(char_hints, Answers, index_of_selected_genre)
    elif selected_genre == 'Family':
        generate_hints(family_hints, Answers, index_of_selected_genre)

if __name__ == '__main__':
    
    while True:

        print('Select a genre')

        print('--------------')

        list_genres(Genres)
        
        print('--------------')
        
        index_of_selected_genre = select_genre(Genres)
        selected_genre = Genres[index_of_selected_genre].title()
        print(index_of_selected_genre)

        print(f'Successfully selected the \"{selected_genre}\" genre!')
        
        main_game(index_of_selected_genre, selected_genre, Answers)
        
        if not replay_game():
            print('Thank you for playing!!!')
            break
            