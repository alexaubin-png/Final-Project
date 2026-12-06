'''
Austin Donohue
Final Project: Word Search
Week 3/Final Code
'''

from random import Random
from string import ascii_uppercase
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


WORD_BANK = (
    "ANT", "BAT", "CAT", "DOG", "FOX", "MAP", "OWL", "SUN",
    "BEAR", "CODE", "FROG", "LAKE", "LOOP", "MOON", "RAIN", "STAR", "WOLF",
    "CLOUD", "COMET", "LEMON", "OCEAN", "ORBIT", "RIVER", "TIGER", "ZEBRA",
)


def generate_puzzle(n, seed=None):
    """Return (grid, hidden_words) for an n by n puzzle, with n at least 3.

    grid is a list of n rows, each a list of n uppercase letters.
    hidden_words contains three different words chosen from the word bank.
    Supply a seed to get the same puzzle again.
    """
    if not isinstance(n, int) or n < 3:
        raise ValueError("Choose a grid size of at least 3.")

    rng = Random(seed)
    words_that_fit = [word for word in WORD_BANK if len(word) <= n]
    hidden_words = rng.sample(words_that_fit, 3)
    directions = [
        (-1, -1), (-1, 0), (-1, 1), (0, -1),
        (0, 1), (1, -1), (1, 0), (1, 1),
    ]
    grid = [[""] * n for _ in range(n)]

    for word in hidden_words:
        for _ in range(200):
            row, col = rng.randrange(n), rng.randrange(n)
            dr, dc = rng.choice(directions)
            last_row = row + (len(word) - 1) * dr
            last_col = col + (len(word) - 1) * dc
            if not (0 <= last_row < n and 0 <= last_col < n):
                continue
            cells = [(row + i * dr, col + i * dc) for i in range(len(word))]
            if all(grid[r][c] in ("", letter) for (r, c), letter in zip(cells, word)):
                for (r, c), letter in zip(cells, word):
                    grid[r][c] = letter
                break
        else:
            # A separate row for each word guarantees they all fit.
            grid = [[""] * n for _ in range(n)]
            for r, fallback_word in zip(rng.sample(range(n), len(hidden_words)), hidden_words):
                c = rng.randrange(n - len(fallback_word) + 1)
                grid[r][c:c + len(fallback_word)] = list(fallback_word)
            break

    for row in grid:
        for col, letter in enumerate(row):
            if not letter:
                row[col] = rng.choice(ascii_uppercase)
    return grid, hidden_words


def show_grid(grid, *, show=True):
    """Draw the numbered board and return its Matplotlib figure.

    Use show=False to create a figure without opening a window.
    """
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    n = len(grid)
    size = min(11, max(6, n * 0.62))
    figure = plt.figure(figsize=(size, size + 0.4), facecolor="#eff4f8")
    ax = figure.add_axes((0.1, 0.13, 0.8, 0.72))
    ax.set(xlim=(0, n), ylim=(n, 0), aspect="equal")
    ax.set_axis_off()
    cell_points = size * 72 * 0.8 / n
    letter_size = min(30, cell_points * 0.40)
    number_size = min(11, cell_points * 0.20)

    for row_index, row in enumerate(grid):
        for col_index, letter in enumerate(row):
            ax.add_patch(Rectangle((col_index + 0.035, row_index + 0.035),
                                   0.93, 0.93, facecolor="white",
                                   edgecolor="#c3d3df", linewidth=1))
            x = col_index + 0.5
            number = row_index * n + col_index + 1
            ax.text(x, row_index + 0.40, letter, ha="center", va="center",
                    fontsize=letter_size, weight="bold", color="#142237")
            ax.text(x, row_index + 0.75, str(number), ha="center", va="center",
                    fontsize=number_size, color="#365d72")

    figure.text(0.5, 0.94, "Word Search", ha="center", va="center",
                fontsize=24, weight="bold", color="#142237")
    figure.text(0.5, 0.885, f"{n} × {n} GRID", ha="center", va="center",
                fontsize=10, weight="bold", color="#365d72")
    figure.text(0.5, 0.065, "Enter cell numbers in word order, separated by commas.",
                ha="center", va="center", fontsize=10, color="#365d72")
    if show:
        plt.show()
    return figure

def get_letter(board, cell_num):
    n = len(board)
    row = (cell_num - 1) // n
    col = (cell_num - 1) % n
    return board[row][col]
    
def check_guess(grid, hidden_words, cell_numbers):
    word = ""
    for cell in cell_numbers:
        word += get_letter(grid, cell)
    reverse_word = word[::-1]
    result = None
    for hw in hidden_words:
        if word == hw or reverse_word ==hw:
            result = hw
            break
        
    return word, result

def play_game():
    grid, hidden_words = generate_puzzle(5)
    total_words = len(hidden_words)
    found_words = []
    
    print("Word Search Guessing Game")
    print(f"Find {total_words} hidden words on the board")
    
    show_grid(grid, show=True)
    
    while len(found_words) < total_words:
        user_input = input("Enter cell numbers separated by commas (or type QUIT): ").strip()
        
        if user_input.upper() == "QUIT":
            break
        
        if not user_input:
            print("Input cannot be blank.")
            continue
    
        try:
            cell_numbers = []
            for item in user_input.split(","):
                cell_numbers.append(int(item))
            
            max_cell = len(grid) * len(grid)
        
            if any(c < 1 or c > max_cell for c in cell_numbers):
                print(f"Invalid cell number, Choose numbers between 1 and 25")
                continue
        
            word, result = check_guess(grid, hidden_words, cell_numbers)
        
            if result:
                if result in found_words:
                    print (f"{result}: already found {len(found_words)} of {total_words}")
                else:
                    found_words.append(result)
                    print(f"{result}: found {len(found_words)} of {total_words}")
            else:
                print(f"{word}: not found")
                
        except ValueError:
            print("Invalid input! please enter numbers seperated by commas")
            
    if len(found_words) == total_words:
        print("Congrats! You found all the words!")
    else:
        print(f"final score {len(found_words)} of {total_words}")
        

if __name__ == "__main__": 
    play_game()