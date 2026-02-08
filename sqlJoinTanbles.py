import sqlite3
import pandas as pd

# connect to database
conn = sqlite3.connect("database.sqlite")
print("Database connected")

# show all tables
tables = pd.read_sql("""
SELECT name FROM sqlite_master
WHERE type='table';
""", conn)
print("\nTables in database:")
print(tables)

# read Player table
player = pd.read_sql("SELECT * FROM Player;", conn)
print("\nPlayer table:")
print(player.head())

# read Player_Salary table
salary = pd.read_sql("SELECT * FROM Player_Salary;", conn)
print("\nPlayer_Salary table:")
print(salary.head())

# join both tables on team name
query = """
SELECT DISTINCT p.nameTeam,
       p.namePlayer,
       s.value,
       p.is_active
FROM Player p
JOIN Player_Salary s
ON p.nameTeam = s.nameTeam;
"""

result = pd.read_sql(query, conn)
print("\nFinal Joined Result:")
print(result)

conn.close()
