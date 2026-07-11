import argparse

from src.log_finder import LogFinder
from src.parser import Parser
from src.database import DatabaseManager
from src.analyzer import Analyzer


def load_database(folder):

    print("Searching log files...")

    finder = LogFinder()
    finder.accumulate_log_file(folder)

    print("Parsing log files...")

    parser = Parser()
    logs = parser.parse_log_files()

    print(f"Parsed {len(logs)} log entries")

    db = DatabaseManager()

    db.drop_table()
    db.create_database()
    db.insert_multiple(logs)

    print("Database created successfully.")


def analyze_database(args):

    db = DatabaseManager()

    analyzer = Analyzer(db)

    if args.report == "summary":
        analyzer.print_summary()

    elif args.report == "level":
        rows = analyzer.filter_by_level(args.value)
        print(*rows, sep="\n")

    elif args.report == "date":
        rows = analyzer.filter_by_date(args.value)
        print(*rows, sep="\n")

    elif args.report == "search":
        rows = analyzer.search_keyword(args.value)
        print(*rows, sep="\n")

    elif args.report == "latest":
        rows = analyzer.latest_logs()
        print(*rows, sep="\n")

    elif args.report == "oldest":
        rows = analyzer.oldest_logs()
        print(*rows, sep="\n")

    elif args.report == "topmsg":
        rows = analyzer.most_common_messages()
        print(*rows, sep="\n")

    elif args.report == "toperror":
        rows = analyzer.get_top_error_message(10)
        print(*rows, sep="\n")


def main():

    parser = argparse.ArgumentParser(
        description="Enterprise Log Analyzer"
    )

    subparsers = parser.add_subparsers(dest="command")

    # -------- load --------

    load_parser = subparsers.add_parser(
        "load",
        help="Parse log files and create database"
    )

    load_parser.add_argument(
        "--folder",
        required=True,
        help=r'Path to the root folder containing .log files. Example: "A:\\AIML\\LogProject"'
    )

    # -------- analyze --------

    analyze_parser = subparsers.add_parser(
        "analyze",
        help="Analyze logs"
    )

    analyze_parser.add_argument(
        "report",
        choices=[
            "summary",
            "level",
            "date",
            "search",
            "latest",
            "oldest",
            "topmsg",
            "toperror"
        ]
    )

    analyze_parser.add_argument(
        "value",
        nargs="?",
        default=None
    )

    args = parser.parse_args()

    if args.command == "load":
        load_database(args.folder)

    elif args.command == "analyze":
        analyze_database(args)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()