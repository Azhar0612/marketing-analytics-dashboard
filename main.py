import pandas as pd
from src.data_cleaning import clean_data
from src.analysis import analyze

# Load data
df = pd.read_csv("data/marketing_data.csv")

print("Initial Data:\n", df.head())

# Clean data
df = clean_data(df)

# Analyze
result = analyze(df)

# Generate report (FIXED)
best_channel = result['ROI'].idxmax()

with open("outputs/report.txt", "w", encoding="utf-8") as f:
    f.write("MARKETING ANALYSIS REPORT\n\n")
    f.write(f"Best Channel: {best_channel}\n")
    f.write("Recommendation: Invest more in this channel.\n")

print("\n✅ Report Generated Successfully")