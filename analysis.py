from pytrends.request import TrendReq
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Connect to Google
pytrends = TrendReq()

# Choose keywords
keywords = ["Data Analyst", "Data Scientist"]

# Build request
pytrends.build_payload(keywords, timeframe='today 5-y')

# Get data
data = pytrends.interest_over_time()

# Remove isPartial column
data = data.drop(columns=['isPartial'])

print(data.head())

# Plot
plt.figure()
sns.lineplot(data=data)
plt.title("Google Search Trends (Last 5 Years)")
plt.xlabel("Year")
plt.ylabel("Search Interest")
plt.show()
