import curses
import random
import time

def main(stdscr):
    # Initialize curses
    curses.curs_set(0)  # Hide cursor
    stdscr.nodelay(1)   # Non-blocking input
    stdscr.timeout(100) # Wait for input for 100ms (game speed)

    # Get terminal size
    sh, sw = stdscr.getmaxyx()
    
    # Initialize snake and food
    snake_x = sw // 4
    snake_y = sh // 2
    snake = [
        [snake_y, snake_x],
        [snake_y, snake_x - 1],
        [snake_y, snake_x - 2]
    ]

    food = [sh // 2, sw // 2]
    stdscr.addch(food[0], food[1], curses.ACS_PI)

    key = curses.KEY_RIGHT

    score = 0

    while True:
        next_key = stdscr.getch()
        key = key if next_key == -1 else next_key

        # Calculate new head position
        new_head = [snake[0][0], snake[0][1]]

        if key == curses.KEY_DOWN or key == ord('s'):
            new_head[0] += 1
        elif key == curses.KEY_UP or key == ord('w'):
            new_head[0] -= 1
        elif key == curses.KEY_LEFT or key == ord('a'):
            new_head[1] -= 1
        elif key == curses.KEY_RIGHT or key == ord('d'):
            new_head[1] += 1

        # Check for game over (wall collision or self collision)
        if (new_head[0] in [0, sh] or 
            new_head[1] in [0, sw] or 
            new_head in snake):
            break

        # Insert new head
        snake.insert(0, new_head)

        # Check for food collision
        if snake[0] == food:
            score += 1
            food = None
            while food is None:
                nf = [
                    random.randint(1, sh - 1),
                    random.randint(1, sw - 1)
                ]
                food = nf if nf not in snake else None
            stdscr.addch(food[0], food[1], curses.ACS_PI)
        else:
            tail = snake.pop()
            stdscr.addch(tail[0], tail[1], ' ')

        # Draw snake head
        try:
            stdscr.addch(snake[0][0], snake[0][1], curses.ACS_CKBOARD)
        except curses.error:
            pass # Ignore if drawing outside bounds (though we check bounds)

        stdscr.refresh()

    # Game over screen
    stdscr.nodelay(0)
    msg = f"Game Over! Score: {score}"
    stdscr.addstr(sh // 2, (sw - len(msg)) // 2, msg)
    stdscr.refresh()
    time.sleep(2)

if __name__ == "__main__":
    curses.wrapper(main)
