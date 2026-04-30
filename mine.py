import tkinter as tk
from random import random

size = 20
mines = 40
board = [[False for _ in range(size)] for _ in range(size)]
boards = size ** 2
p = mines / size ** 2

for i in range(size):
    for j in range(size):
        if boards <= mines or random() < p and mines > 0:
            board[i][j] = '#'
            mines -= 1
        else:
            board[i][j] = '.'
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
def open8(a, b):
    if not (0 <= a < size and 0 <= b < size):
        return
    if opened[a][b] or flagged[a][b]:
        return
    opened[a][b] = True

    if board[a][b] == '#':
        buttons[i][j].config(text='💣', bg='red')
        bomb()
        return
    
    count = minesCountor(a, b)
    if count == 0:
        buttons[a][b].config(text='', bg='lightgray')
    else:
        buttons[a][b].config(text=str(count), bg='lightgray')
        return
    
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx != 0 or dy != 0:
                open8(a + dx, b + dy)


# 우클릭
def right_click(i, j):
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
    for i in range(size):
        for j in range(size):
            if board[i][j] == '#':
                buttons[i][j].config(text='💣', bg='red')
            else:
                count = minesCountor(i, j)
                if count == 0:
                    buttons[i][j].config(text='', bg='lightgray')
                else:
                    buttons[i][j].config(text=str(count), bg='lightgray')

# 더블 클릭 time func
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

# 첫 클릭 안전 (클릭 후 지뢰 생성)

# 승리 조건

# 재시작










root = tk.Tk()
root.title("지뢰찾기")

buttons = [[None for _ in range(size)] for _ in range(size)]
opened = [[False for _ in range(size)] for _ in range(size)]
flagged = [[False for _ in range(size)] for _ in range(size)]

def click(i, j):
    open8(i, j)

for i in range(size):
    for j in range(size):
        btn = tk.Button(root, width=3, height=1, command=lambda x=i, y=j: click(x, y))
        btn.grid(row=i, column=j)
        btn.bind("<Button-3>", lambda e, x=i, y=j: right_click(x, y))
        btn.bind("<Double-Button-1>", lambda e, x=i, y=j: double_click(x, y))
        buttons[i][j] = btn

root.mainloop()
