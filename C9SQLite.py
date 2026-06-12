import sqlite3
import pandas as pd
conn = sqlite3.connect(r"database.sqlite")
tables = pd.read_sql("""SELECT * FROM sqlite_master WHERE type = 'table';""", conn)
print(tables)
Team = pd.read_sql("""SELECT * FROM Team """, conn)
print(Team)

Match = pd.read_sql("""SELECT * FROM Match """, conn)
print(Match)

Season_id = int(input("Enter a season id or year"))
query = """SELECT AVG(Win_Margin), Match_Winner FROM Match 
WHERE Season_id = ?
GROUP BY Match_Winner
ORDER BY AVG(Win_Margin)"""

AVGWinMarginANDMatchWinner = pd.read_sql(query, conn, params=(Season_id,))
print(AVGWinMarginANDMatchWinner)

Season_id1 = int(input("Enter a season id or year"))
Season_id2 = int(input("Enter anouther season id or year"))
query = """SELECT AVG(Win_Margin), Match_Winner FROM Match 
WHERE Season_id IN (?,?)
GROUP BY Match_Winner
ORDER BY AVG(Win_Margin)"""
AVGWinMarginANDMatchWinner1 = pd.read_sql(query, conn, params=(Season_id1,Season_id2))
print(AVGWinMarginANDMatchWinner1)

season = [7,8,9]
placeholder = ','.join(['?']*len(season))
query3 = f"""SELECT AVG(Win_Margin), Match_Winner FROM Match 
WHERE Season_id IN ({placeholder})
GROUP BY Match_Winner
ORDER BY AVG(Win_Margin)"""
AVGWinMarginANDMatchWinner2 = pd.read_sql(query3, conn, params=(season))
print(AVGWinMarginANDMatchWinner2)

Team_id = int(input("enter any team id "))
query4 = """SELECT * FROM Match
WHERE Match_Winner = ?"""
MatchWinMI = pd.read_sql(query4, conn, params=(Team_id,))
print(MatchWinMI)