from pathlib import Path
import numpy as np
import pandas as pd
import sqlite3

folder = Path(__file__).resolve().parent
from common import report

rng = np.random.default_rng(42)
staff = pd.DataFrame({'team': rng.choice(['Sales','Engineering','Operations','Support'],1200)})
staff['departed'] = rng.binomial(1, staff.team.map({'Sales':.18,'Engineering':.08,
                                                  'Operations':.12,'Support':.16}))
with sqlite3.connect(':memory:') as db:
    staff.to_sql('staff', db, index=False)
    table = pd.read_sql_query('''
        SELECT team, COUNT(*) AS initial, SUM(departed) AS exits,
               100.0 * SUM(departed) / COUNT(*) AS rate
        FROM staff GROUP BY team ORDER BY rate DESC
    ''', db)
assert table.exits.sum() == staff.departed.sum()
table.to_csv(folder/'teams.csv', index=False)
report(folder, table.team, table.rate, 'Annual cohort exit rate / %',
       f'{table.team.iloc[0]} had the highest rate, with {table.exits.iloc[0]} exits from {table.initial.iloc[0]} starting employees.')
