'''
Austin Donohue
Final Project: Word Search
Week 2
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
    result = "found" if word in hidden_words else "not_found"
    return word, result


if __name__ == "__main__": 
    grid, hidden_words = generate_puzzle(5)
    
    sample_guesses = [[8, 9, 10], [20, 19, 18], [1, 2, 3]]
    
    for guess in sample_guesses:
        word, result = check_guess(grid, hidden_words, guess)
        cell_str = ""
        for i, c in enumerate(guess):
            if i > 0:
                cell_str += ","
            cell_str += str(c)
        print(f"{cell_str} -> {word}: {result}")
    
    show_grid(grid)