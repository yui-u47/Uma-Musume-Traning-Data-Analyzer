import argparse

from scripts.commands import SummaryCommand, TitlesCommand


def BuildParser() -> argparse.ArgumentParser:
    parser:argparse.ArgumentParser = argparse.ArgumentParser(
        description="Get data-sustented help to train your umas."
    )

    subParsers = parser.add_subparsers(dest="command", required=True)

    #Titles
    PTitles = subParsers.add_parser("show-titles", help="Show the titles of the existing umas")
    PTitles.add_argument("-f", "--filter", default='all', help='Filter the umas by distinct aspects')
    PTitles.add_argument("-s", "--sort", default='NAME', help='Sort the umas however you like. For more information of how to use this command search for pandas sorting.')
    PTitles.set_defaults(func=TitlesCommand)

    #Summary
    PSummary = subParsers.add_parser("summary", help="Shows the amount of data inside an uma list.")
    PSummary.add_argument("title", type=str ,help="The title of an uma ")
    PSummary.set_defaults(func=SummaryCommand)

    return parser

if __name__ == "__main__":
    parser:argparse.ArgumentParser = BuildParser()
    args = parser.parse_args()
    args.func(args)
