import tkinter as tk
from random import random

def select_mode(key, window):
    global selected_size, selected_mines
    selected_size, selected_mines = mode[key]
    window.destroy()

def start_window():
    start = tk.Tk()
    start.title("난이도 선택")

    tk.Label(start, text="난이도를 선택하세요", font=("Arial", 14)).pack(pady=10)

    tk.Button(start, text="Easy", command=lambda: select_mode("easy", start)).pack(pady=5)
    tk.Button(start, text="Normal", command=lambda: select_mode("normal", start)).pack(pady=5)
    tk.Button(start, text="Hard", command=lambda: select_mode("hard", start)).pack(pady=5)

    start.mainloop()

# 지뢰 생성
def genMine(safe_x, safe_y):
    global mines, boards, p

    for i in range(size):
        for j in range(size):
            if abs(i - safe_x) <= 1 and abs(j - safe_y) <= 1:
                board[i][j] = '.'
                boards -= 1
                continue

            if boards <= mines or random() < p and mines > 0:
                board[i][j] = '#'
                mines -= 1
            else:
                board[i][j] = '.'

            p = mines / boards
            boards -= 1

# 숫자
def minesCountor(a, b):
    count = 0
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue
            nx = a + dx
            ny = b + dy
            if 0 <= nx < size and 0 <= ny < size:
                if board[nx][ny] == '#':
                    count += 1
    
    return count

# 빈칸 확장
def open8(i, j):
    global game_over
    if game_over == True:
        return
    if not (0 <= i < size and 0 <= j < size):
        return
    if opened[i][j] or flagged[i][j]:
        return
    opened[i][j] = True

    if board[i][j] == '#':
        buttons[i][j].config(text='💣', bg='red')
        bomb()
        return
    
    count = minesCountor(i, j)
    if count == 0:
        buttons[i][j].config(text='', bg='lightgray')
    else:
        buttons[i][j].config(text=str(count), bg='lightgray')
        return
    
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx != 0 or dy != 0:
                open8(i + dx, j + dy)

# 우클릭
def right_click(i, j):
    global game_over
    if game_over == True:
        return
    
    if opened[i][j]:
        return

    if flagged[i][j]:
        buttons[i][j].config(text='')
        flagged[i][j] = False
    else:
        buttons[i][j].config(text='🚩')
        flagged[i][j] = True

# 틀릴시 모든칸 열기
def bomb():
    global game_over
    game_over = True
    for i in range(size):
        for j in range(size):
            if board[i][j] == '#':
                buttons[i][j].config(text='💣', bg='red')
                # opened[i][j] = True
            else:
                count = minesCountor(i, j)
                if count == 0:
                    buttons[i][j].config(text='', bg='lightgray')
                else:
                    buttons[i][j].config(text=str(count), bg='lightgray')
    
    show_fail_window()

# 더블 클릭
def double_click(i, j):
    count = minesCountor(i, j)
    neighbors = [
    (i + dx, j + dy)
    for dx in [-1, 0, 1]
    for dy in [-1, 0, 1]
    if not (dx == 0 and dy == 0)
    if 0 <= i + dx < size and 0 <= j + dy < size
    ]

    flag_count = sum(flagged[x][y] for x, y in neighbors)

    if flag_count == count:
        for x, y in neighbors:
            if not flagged[x][y]:
                open8(x, y)

# 승리 조건
def mineEnd() -> bool:
    # 지뢰가 아닌 모든칸이 열렸을때
    for i in range(size):
        for j in range(size):
            if (board[i][j] == '.' and opened[i][j] == True) or board[i][j] == '#':
                continue
            return False
    return True

def show_win_window():
    win = tk.Toplevel()
    win.title("승리!")

    label = tk.Label(win, text="🎉 승리했습니다! 🎉", font=("Arial", 16))
    label.pack(padx=20, pady=20)

    btn = tk.Button(win, text="닫기", command=lambda: restart(win, n=0))
    btn.pack(pady=10)

    btn1 = tk.Button(win, text="새로운 게임", command=lambda: restart(win, n=1))
    btn1.pack(pady=10)

# 실패
def show_fail_window():
    fail = tk.Toplevel()
    fail.title("실패!")

    label = tk.Label(fail, text="당신은 실패한!", font=("Arial", 16))
    label.pack(padx=20, pady=20)

    btn_end = tk.Button(fail, text="닫기", command=lambda: restart(fail, n=0))
    btn_end.pack(pady=10)

    btn_restart = tk.Button(fail, text="새로운 놀이", command=lambda: restart(fail, n=1))
    btn_restart.pack(pady=10)


def check_win():
    global game_over
    if not game_over and mineEnd():
        game_over = True
        show_win_window()

def restart(_result, n):
    _result.destroy()
    root.destroy()
    # 0 -> 종료 1 -> 재시작
    if n == 1:
        main()

# 클릭
def click(i, j):
    global first_click

    if first_click:
        genMine(i, j)
        first_click = False
    open8(i, j)

    check_win()

def main():
    global selected_size, selected_mines, mode
    global size, mines, board, boards, p
    global root, buttons, opened, flagged
    global first_click, game_over

    selected_size = None
    selected_mines = None
    mode = {"easy" : [10, 15], "normal" : [20, 60], "hard" : [25, 120]}

    start_window()

    if selected_size is None:
        exit()

    size = selected_size
    mines = selected_mines
    board = [[False for _ in range(size)] for _ in range(size)]
    boards = size ** 2
    p = mines / boards

    root = tk.Tk()
    root.title("지뢰찾기")

    buttons = [[None for _ in range(size)] for _ in range(size)]
    opened = [[False for _ in range(size)] for _ in range(size)]
    flagged = [[False for _ in range(size)] for _ in range(size)]

    first_click = True
    game_over = False

    for i in range(size):
        for j in range(size):
            btn = tk.Button(root, width=3, height=1, command=lambda x=i, y=j: click(x, y))
            btn.grid(row=i, column=j)
            btn.bind("<Button-3>", lambda e, x=i, y=j: right_click(x, y))
            btn.bind("<Double-Button-1>", lambda e, x=i, y=j: double_click(x, y))
            buttons[i][j] = btn

    root.mainloop()

main()