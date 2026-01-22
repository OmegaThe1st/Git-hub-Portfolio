# Quiz Game

# Categories and Questions

quiz_data = {
    'Math': 
    [
        {
            'math_questions': 'What are the first 3 digits of Pi?',
            'choices': [3.00, 3.12, 3.10, 3.14],
            'answer': '4'
        }

    ],

    'History': 
    [
        {
            'history_questions': 'This dictator was known for his xenophobia against jews.',
            'choices': ['Alexander The Great', 'Joseph Stalin', 'King David', 'Hitler'],
            'answer': '4'
        }
    ],

    'Music': 
    [
        {
            'music_questions': 'A ___ note is 4 beats in a 4/4 timing.',
            'choices': ['Whole', 'Half', 'Fourth', 'Quarter'],
            'answer': '1'
         }
    ],

    'Bible': 
    [
        {
            'bible_questions': 'How long were the jews held captive in Egypt?',
            'choices': ['40 years', '400 years', '307 years', '225 years'],
            'answer': '2'
         }
    ]
}

def display_category(data):
    
    print('Select a category')

    for i, category in enumerate(data):
        print(f'#{i+1}: {category}')

def display_questions(category, data):

    if category == '1':
        category = 'Math'
    elif category == '2':
        category = 'History'
    elif category == '3':
        category = 'Music'
    elif category == '4':
        category = 'Bible'

    question = data[category][0][f'{category.lower()}_questions']
    choices = data[category][0]['choices']

    print('------------------------------------------------------------')
    
    print(f'Q: {question}')

    print('------------------------------------------------------------')

    for i, choice in enumerate(choices):
            print(f'{i+1}. {choice}')
    
    print('------------------------------------------------------------')

def choose_category(data):

    while True:

        chosen_category = input('Enter # of category you wish to select: ')

        if chosen_category == '1':
            return 'Math'
        elif chosen_category =='2':
            return 'History'
        elif chosen_category =='3':
            return 'Music'
        elif chosen_category == '4':
            return 'Bible'
        else:
            print('Select a valid response')
        break

def choice_handler(answer):
    
    while True:
        choice = input('Enter your choice: ')

        if choice == answer:
            print('Congrats, you win!')
            break
        elif choice != answer and choice.isnumeric():
            print('Try again!')
        else:
            print('Enter a valid nubmer')  

def play_game(data):
    print('------------------------------------------------------------')
    print('Welcome to the quiz game!!!')
    print('------------------------------------------------------------')

    display_category(quiz_data)
        
    category = choose_category(quiz_data)
    answer = quiz_data[category][0]['answer']

    display_questions(category, quiz_data)

    choice_handler(answer)

def play_again():
    while True:
        print('Pick yes or no')
        play_again = input('Play again?: ').strip().lower()

        if play_again  == 'yes':
            return True
        elif play_again == 'no':
            return False
        else:
            print('Pick valid option')


if __name__ == '__main__':
    
    while True:
        
        play_game(quiz_data)
        
        if not play_again():
            print('------------------------------------------------------------')
            print('Thank you for playing!')
            print('------------------------------------------------------------')
            break

