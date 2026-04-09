from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle
from kivy.clock import Clock
from kivy.core.window import Window
import random

# Game constants
GRID_SIZE = 20
INITIAL_SNAKE_LENGTH = 3
MOVE_SPEED = 0.1  # Seconds per move

class SnakeGame(Widget):
    def __init__(self, **kwargs):
        super(SnakeGame, self).__init__(**kwargs)
        self.snake = []
        self.food = None
        self.direction = 'right'
        self.score = 0
        self.game_over = False

        # Bind keyboard events
        Window.bind(on_key_down=self._on_keyboard_down)
        
        # Start game loop
        self.reset_game()
        Clock.schedule_interval(self.update, MOVE_SPEED)

    def reset_game(self):
        # Clear graphics and snake
        self.canvas.clear()
        self.snake = []
        self.direction = 'right'
        self.score = 0
        self.game_over = False

        # Initialize snake in middle of screen
        start_x = (self.width // (2 * GRID_SIZE)) * GRID_SIZE
        start_y = (self.height // (2 * GRID_SIZE)) * GRID_SIZE
        for i in range(INITIAL_SNAKE_LENGTH):
            self.snake.append([start_x - i * GRID_SIZE, start_y])

        self.spawn_food()
        self.draw()

    def spawn_food(self):
        # Generate random food position on grid
        while True:
            fx = random.randint(0, (self.width // GRID_SIZE) - 1) * GRID_SIZE
            fy = random.randint(0, (self.height // GRID_SIZE) - 1) * GRID_SIZE
            if [fx, fy] not in self.snake:
                self.food = [fx, fy]
                break

    def _on_keyboard_down(self, instance, key, scancode, codepoint, modifiers):
        # Change direction based on keyboard input
        if (key == 273 or codepoint == 'w') and self.direction != 'down':
            self.direction = 'up'
        elif (key == 274 or codepoint == 's') and self.direction != 'up':
            self.direction = 'down'
        elif (key == 276 or codepoint == 'a') and self.direction != 'right':
            self.direction = 'left'
        elif (key == 275 or codepoint == 'd') and self.direction != 'left':
            self.direction = 'right'

    def update(self, dt):
        if self.game_over:
            return

        # Calculate new head position
        head_x, head_y = self.snake[0]
        if self.direction == 'up':
            head_y += GRID_SIZE
        elif self.direction == 'down':
            head_y -= GRID_SIZE
        elif self.direction == 'left':
            head_x -= GRID_SIZE
        elif self.direction == 'right':
            head_x += GRID_SIZE

        # Check for game over (wall or self collision)
        if (head_x < 0 or head_x >= self.width or
            head_y < 0 or head_y >= self.height or
            [head_x, head_y] in self.snake):
            self.game_over = True
            # Optional: Add Game Over message here
            self.reset_game()
            return

        # Move snake
        self.snake.insert(0, [head_x, head_y])

        # Check for food collision
        if [head_x, head_y] == self.food:
            self.score += 1
            self.spawn_food()
        else:
            self.snake.pop()

        self.draw()

    def draw(self):
        # Clear and redraw the canvas
        self.canvas.clear()
        with self.canvas:
            # Draw food
            Color(1, 0, 0)  # Red food
            Rectangle(pos=self.food, size=(GRID_SIZE, GRID_SIZE))

            # Draw snake
            Color(0, 1, 0)  # Green snake
            for segment in self.snake:
                Rectangle(pos=segment, size=(GRID_SIZE, GRID_SIZE))

class SnakeApp(App):
    def build(self):
        return SnakeGame()

if __name__ == '__main__':
    SnakeApp().run()
