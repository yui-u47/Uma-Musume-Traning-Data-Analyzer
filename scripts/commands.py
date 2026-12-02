import argparse
import sys

import pandas as pd

DOCUMENT_ID:str = "1Axt8wCL-um4cg6LLgkkUrH3iEzycwukGivAwNIaQWso"
URL:str = f"https://docs.google.com/spreadsheets/d/{DOCUMENT_ID}/export?format=csv&gid=[GID]"

with open('data/uma-data.csv', 'rb') as file:
    GIDS:pd.DataFrame = pd.read_csv(file)

def __GetData(title:str) -> pd.DataFrame:
    matches:pd.Series = GIDS.loc[GIDS['TITLE'] == title, 'GID']

    if matches.empty:
        print(f"Error: Title '{title}' not found.")
        sys.exit(1)

    gid:str = str(matches.iloc[0])
    df:pd.DataFrame = pd.read_csv(URL.replace('[GID]',gid))
    return df

def TitlesCommand(args:argparse.Namespace) -> None:
    df:pd.DataFrame = pd.DataFrame()

    match args.filter:
        case 'all':
            df['NAME'] = GIDS['NAME']
            df['TITLE'] = GIDS['TITLE']

            df = df.sort_values(by=(args.sort).upper(), ignore_index=True)
        case 'stallion':
            df['NAME'] = GIDS[(GIDS['GENDER'] == 'M') | (GIDS['GENDER'] == 'I')]['NAME']
            df['TITLE'] = GIDS[(GIDS['GENDER'] == 'M') | (GIDS['GENDER'] == 'I')]['TITLE']

            df = df.sort_values(by=(args.sort).upper(), ignore_index=True)
        case 'mare':
            df['NAME'] = GIDS[(GIDS['GENDER'] == 'F') | (GIDS['GENDER'] == 'I')]['NAME']
            df['TITLE'] = GIDS[(GIDS['GENDER'] == 'F') | (GIDS['GENDER'] == 'I')]['TITLE']

            df = df.sort_values(by=(args.sort).upper(), ignore_index=True)

    print(df.to_string())

def SummaryCommand(args:argparse.Namespace) -> None:
    df:pd.DataFrame = __GetData(args.title)
    print(df.value_counts().sum())
