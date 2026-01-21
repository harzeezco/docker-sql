import sys
import pandas as pd

# print('arguments:', sys.argv)
# day = int(sys.argv[1])
# print('day:', day)

ps = pd.DataFrame({"days": [1, 2], "passengers": [3, 4]})
ps['month'] = 12
print(ps.head())

ps.to_parquet(f"output_day_{sys.argv[1]}.parquet")
