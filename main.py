import sys

from core.app import HomebotApplication


def main() -> int:
    """Application entry point."""
    app = HomebotApplication(sys.argv)
    return app.run()


if __name__ == "__main__":
    raise SystemExit(main())