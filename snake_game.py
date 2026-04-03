"""
貪吃蛇（使用 Python 內建 turtle，不需安裝 pygame）
操作：方向鍵 或 WASD
"""

import random
import turtle

CELL = 20
COLS, ROWS = 24, 18
WIDTH, HEIGHT = COLS * CELL, ROWS * CELL
SPEED_MS = 120  # 越小越快


def grid_to_xy(col: int, row: int) -> tuple[float, float]:
    """網格 (col,row) -> 畫布座標（蛇頭在網格中心）"""
    x = -WIDTH / 2 + col * CELL + CELL / 2
    y = -HEIGHT / 2 + row * CELL + CELL / 2
    return x, y


def main() -> None:
    screen = turtle.Screen()
    screen.setup(WIDTH + 80, HEIGHT + 80)
    screen.bgcolor("#1a1a2e")
    screen.title("貪吃蛇 Snake (turtle)")
    # 顯示在終端機的提示訊息，方便你確認程式已正常啟動
    print("Snake 已啟動：用方向鍵或 WASD 操作，空白鍵在 Game Over 後重開。")
    screen.tracer(0)

    pen = turtle.Turtle()
    pen.hideturtle()
    pen.penup()
    pen.speed(0)

    writer = turtle.Turtle()
    writer.hideturtle()
    writer.penup()
    writer.color("white")
    writer.goto(0, HEIGHT / 2 + 10)

    # 蛇身： [(col,row), ...]，頭在 index 0
    start_col, start_row = COLS // 2, ROWS // 2
    snake: list[tuple[int, int]] = [
        (start_col, start_row),
        (start_col - 1, start_row),
        (start_col - 2, start_row),
    ]
    direction = (1, 0)  # 向右
    next_direction = direction
    score = 0

    def random_food() -> tuple[int, int]:
        while True:
            c = random.randrange(COLS)
            r = random.randrange(ROWS)
            if (c, r) not in snake:
                return c, r

    food = random_food()
    game_over = False

    def draw_cell(col: int, row: int, color: str) -> None:
        x, y = grid_to_xy(col, row)
        half = CELL / 2 - 1
        pen.goto(x - half, y - half)
        pen.color(color)
        pen.fillcolor(color)
        pen.begin_fill()
        for _ in range(2):
            pen.forward(CELL - 2)
            pen.left(90)
            pen.forward(CELL - 2)
            pen.left(90)
        pen.end_fill()

    def draw_all() -> None:
        pen.clear()
        # 邊框
        pen.color("#16213e")
        pen.goto(-WIDTH / 2, -HEIGHT / 2)
        pen.pendown()
        pen.goto(WIDTH / 2, -HEIGHT / 2)
        pen.goto(WIDTH / 2, HEIGHT / 2)
        pen.goto(-WIDTH / 2, HEIGHT / 2)
        pen.goto(-WIDTH / 2, -HEIGHT / 2)
        pen.penup()
        for i, (c, r) in enumerate(snake):
            shade = "#4ade80" if i == 0 else "#22c55e"
            draw_cell(c, r, shade)
        fc, fr = food
        draw_cell(fc, fr, "#facc15")

    def set_dir(dx: int, dy: int) -> None:
        nonlocal next_direction
        if game_over:
            return
        ox, oy = direction
        # 不允許直接掉頭
        if (dx, dy) == (-ox, -oy):
            return
        next_direction = (dx, dy)

    screen.listen()
    screen.onkey(lambda: set_dir(0, 1), "Up")
    screen.onkey(lambda: set_dir(0, -1), "Down")
    screen.onkey(lambda: set_dir(-1, 0), "Left")
    screen.onkey(lambda: set_dir(1, 0), "Right")
    screen.onkey(lambda: set_dir(0, 1), "w")
    screen.onkey(lambda: set_dir(0, -1), "s")
    screen.onkey(lambda: set_dir(-1, 0), "a")
    screen.onkey(lambda: set_dir(1, 0), "d")

    def tick() -> None:
        nonlocal direction, snake, food, score, game_over

        if game_over:
            return

        direction = next_direction
        hx, hy = snake[0]
        dx, dy = direction
        nx, ny = hx + dx, hy + dy

        if nx < 0 or nx >= COLS or ny < 0 or ny >= ROWS:
            game_over = True
        elif (nx, ny) in snake:
            game_over = True
        else:
            snake.insert(0, (nx, ny))
            if (nx, ny) == food:
                score += 1
                food = random_food()
            else:
                snake.pop()

        writer.clear()
        if game_over:
            writer.goto(0, 0)
            writer.write(
                f"Game Over! 分數: {score}\n按空白鍵重來",
                align="center",
                font=("Microsoft JhengHei", 18, "bold"),
            )
        else:
            writer.goto(0, HEIGHT / 2 + 10)
            writer.write(
                f"分數: {score}  |  方向鍵 / WASD",
                align="center",
                font=("Microsoft JhengHei", 14, "normal"),
            )

        draw_all()
        screen.update()
        if not game_over:
            screen.ontimer(tick, SPEED_MS)

    def restart() -> None:
        nonlocal snake, direction, next_direction, food, score, game_over
        snake = [
            (start_col, start_row),
            (start_col - 1, start_row),
            (start_col - 2, start_row),
        ]
        direction = (1, 0)
        next_direction = direction
        score = 0
        food = random_food()
        game_over = False
        writer.clear()
        screen.ontimer(tick, SPEED_MS)

    screen.onkey(restart, "space")

    tick()
    turtle.done()


if __name__ == "__main__":
    main()
