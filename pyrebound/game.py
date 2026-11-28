"""Minimal terminal Brick Breaker (Rich edition).

 One ball, one paddle, bricks that break in a single hit.
 Controls: LEFT/RIGHT arrows (or A/D), Q or Esc to quit.

Works on Windows, Linux, macOS.
"""

import time

from rich.console import Console, Group
from rich.live import Live
from rich.panel import Panel
from rich.text import Text

from .input_handler import InputHandler

WIDTH = 20          
HEIGHT = 20         
BRICK_ROWS = 4      
PADDLE_W = 5
TICK = 0.07        

ROW_STYLES = ["#fc0313", "#fcdf00", "#49fc03", "#1002d1"]


class Game:
    def __init__(self):
        self.bricks = {(x, y) for y in range(1, 1 + BRICK_ROWS) for x in range(WIDTH)}
        self.total = len(self.bricks)
        self.paddle_x = (WIDTH - PADDLE_W) // 2  
        self.bx = WIDTH // 2
        self.by = HEIGHT - 3
        self.dx, self.dy = 1, -1
        self.state = "playing"      # "playing" | "won" | "lost"

    @property
    def score(self):
        return self.total - len(self.bricks)

    def move_paddle(self, delta):
        self.paddle_x = max(0, min(WIDTH - PADDLE_W, self.paddle_x + delta))

    def step(self):
        nx, ny = self.bx + self.dx, self.by + self.dy

        # side walls and ceiling
        if nx < 0 or nx >= WIDTH:
            self.dx = -self.dx
            nx = self.bx + self.dx
        if ny < 0:
            self.dy = -self.dy
            ny = self.by + self.dy

        # remove brick and bounce vertically
        if (nx, ny) in self.bricks:
            self.bricks.discard((nx, ny))
            self.dy = -self.dy
            ny = self.by + self.dy
            if not self.bricks:
                self.bx, self.by = nx, ny
                self.state = "won"
                return

        # paddle row
        if ny >= HEIGHT - 1:
            if self.paddle_x <= nx < self.paddle_x + PADDLE_W:
                self.dy = -1
                ny = self.by + self.dy
                pos = nx - self.paddle_x          # steer by where it hit
                if pos < PADDLE_W // 3:
                    self.dx = -1
                elif pos >= PADDLE_W - PADDLE_W // 3:
                    self.dx = 1
            else:
                self.bx, self.by = nx, ny
                self.state = "lost"
                return

        self.bx, self.by = nx, ny

        

 
    def render(self):
        # rich renderable for Current frames 
        field = Text(no_wrap=True)
        for y in range(HEIGHT):
            for x in range(WIDTH):
                if (x, y) == (self.bx, self.by):
                    field.append("● ", style="bold white")
                elif (x, y) in self.bricks:
                    field.append("██", style=ROW_STYLES[(y - 1) % len(ROW_STYLES)])
                elif y == HEIGHT - 1 and self.paddle_x <= x < self.paddle_x + PADDLE_W:
                    field.append("▀▀", style="#fc03b6")  # "▀▀" -> these are just unicode blocks
                else:
                    field.append("  ")
            if y < HEIGHT - 1:
                field.append("\n")

        panel = Panel(
            field,
            title="BRICK BREAKER",
            subtitle=f"Score {self.score}/{self.total}",
            width=WIDTH * 2 + 4,
            border_style="#fcd703",
        )
        help_line = Text("←/→ or A/D move   Q quit", style="dim", justify="center")
        return Group(panel, help_line)


    def run(self):
        console = Console()
        quit_requested = False

        with InputHandler() as inp, Live(self.render(), console=console, screen=True, auto_refresh=False) as live:
            while self.state == "playing":
                start = time.time()

                for key in inp.get_keys():
                    if key in ("LEFT", "a", "A"):
                        self.move_paddle(-3)
                    elif key in ("RIGHT", "d", "D"):
                        self.move_paddle(3)
                    elif key in ("q", "Q", "ESC"):
                        quit_requested = True

                if quit_requested:
                    break

                self.step()
                live.update(self.render(), refresh=True)

                time.sleep(max(0, TICK - (time.time() - start)))

    #   Live(screen=True) restores the normal screen, so print the result afterwards
        if self.state == "won":
            console.print("[bold green]You cleared all the bricks. You win !! >>__<< [/]")
        elif self.state == "lost":
            console.print(f"[bold red]Game over.[/] You broke {self.score} bricks.")
        else:
            console.print("Bye!")


     




