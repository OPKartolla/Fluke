import random
import sqlite3

def run_coin():
    return random.choice(['Tails', 'Heads'])

def run_dice():
    return random.randint(1, 34)

def run_walk(size):
    position = 0
    path = [0]
    for _ in range(size):
        step = random.choice([-1, 1])
        position += step
        path.append(position)
    return path

def run_wheel(options, weights):
    return random.choices(options, weights, k=1)

connection = sqlite3.connect('fluke.db')
cursor = connection.cursor()

connection.execute("""
    CREATE TABLE IF NOT EXISTS executions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT
    )
""")
connection.execute("""
    CREATE TABLE IF NOT EXISTS results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        execution_id INTEGER,
        phase INTEGER,
        value TEXT,
        FOREIGN KEY (execution_id) REFERENCES executions (id)
    )
""")

def saving(sim_type, sim_result):
    cursor.execute("INSERT INTO executions (type) VALUES (?)", (sim_type,))
    execution_id = cursor.lastrowid

    if isinstance(sim_result, list):
        for phase, value in enumerate(sim_result):
            connection.execute('INSERT INTO results (execution_id, phase, value) VALUES (?, ?, ?)', (execution_id , phase, str(value)))
    else:
        connection.execute('INSERT INTO results (execution_id, phase, value) VALUES (?, ?, ?)', (execution_id, 0, str(sim_result)))
    connection.commit()
    print(f'[{sim_type}] has been saved ! Its ID is - {execution_id} | Result - {sim_result}')

print ('~~~ Fluke Simulator Starting ~~~')

while(True):
    action_choice = input('Enter the type of simulator you want between the options available ~ 1 - Coin Flipping | 2 - Aleatory Walk | 3 - Dice Throwing | 4 - Weighted Wheel | 5 - All at Once | 6 - Play in a row ~ or 0 to leave --- ')
    match action_choice:
        case '1':
            res = run_coin()
            saving('Coin', res)
        case '2':
            size = int(input('\nHow many steps for the walk? '))
            res = run_walk(size)
            saving('Walk', res)
        case '3':
            res = run_dice()
            saving('Dice', res)
        case '4':
            options = input('\nHow options do you wanna for the spin? ').split(',')
            weights = input('\nHow will the weights be distributed among the options? ').split(',')
            weights = [float(i) for i in weights]
            res = run_wheel(options, weights)[0]
            saving('Wheel', res)
        case '5':
            size = int(input('\nHow many steps for the walk? '))
            res = run_coin()
            saving('Coin', res)
            res = run_walk(size)
            saving('Walk', res)
            res = run_dice()
            saving('Dice', res)
            options = input('\nHow options do you wanna for the spin? ').split(',')
            weights = input('\nHow will the weights be distributed among the options? ').split(',')
            weights = [float(i) for i in weights]
            res = run_wheel(options, weights)[0]
            saving('Wheel', res)
        case '6':
            row_choice = input('\nWich option do you wanna play in a row? (Only options 1, 3 and 4 are available) |-> ')
            row_times = int(input('\nHow much plays do you wanna have? |-> '))
            res = []
            match row_choice:
                case '1':
                    res = [run_coin() for i in range(row_times)]
                    saving('Coin', res)
                case '3':
                    res = [run_dice() for i in range(row_times)]
                    saving('Dice', res)
                case '4':
                    options = input('\nHow options do you wanna for the spin? |-> ').split(',')
                    weights = input('\nHow will the weights be distributed among the options? |-> ').split(',')
                    weights = [float(i) for i in weights]
                    res = [run_wheel(options, weights)[0] for i in range(row_times)]
                    saving('Wheel', res)
                case _:
                    print('Type a valid option')
        case '0':
            print('Leaving the Fluke ...')
            break
        case _:
            print('Type a valid option')
connection.close()