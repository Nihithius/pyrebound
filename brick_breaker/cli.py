import argparse
import sys
from .game import Game

def game_parser() -> argparse.ArgumentParser:

    parser = argparse.ArgumentParser(prog="Brick-breaker", description="Brick breaker game for terminal")

    parser.add_argument("--break",
                        dest="start_game",action="store_true",help="Start the Brick-breaker game")
    parser.add_argument("--version",action="version",version="brick-breaker 0.1.0")


   

    return parser

def main():
    parser = game_parser()
    args = parser.parse_args()

    if args.start_game:
        game = Game()
        game.run()
    else:
        parser.print_help()

    return 0


if __name__ =="__main__":
    main()

