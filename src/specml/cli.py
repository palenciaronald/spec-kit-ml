import sys


def main():
    if sys.argv[1:2] == ["iterate"]:
        from .iteration import cli

        return cli(sys.argv[2:])
    if sys.argv[1:2] == ["mvp"]:
        from .mvp import cli

        return cli(sys.argv[2:])
    if sys.argv[1:2] == ["discover"]:
        from .discovery import cli

        return cli(sys.argv[2:])
    if sys.argv[1:] in ([], ["--help"], ["-h"]):
        print("Usage: specml {discover,run,mvp,iterate} [options]")
        return 0
    from .engine import main as run

    return run()
