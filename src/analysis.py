import matplotlib.pyplot as plt

def analyze(df):

    df['CTR'] = df['Clicks'] / df['Impressions']
    df['Conversion_Rate'] = df['Conversions'] / df['Clicks']
    df['ROI'] = (df['Revenue'] - df['Cost']) / df['Cost']

    channel_perf = df.groupby('Channel').mean()

    print("\n📊 Channel Performance:\n", channel_perf)

    # ROI Chart
    plt.figure()
    channel_perf['ROI'].plot(kind='bar')
    plt.title("ROI by Channel")
    plt.savefig("outputs/charts/roi.png")

    # Conversion Chart
    plt.figure()
    channel_perf['Conversion_Rate'].plot(kind='bar')
    plt.title("Conversion Rate by Channel")
    plt.savefig("outputs/charts/conversion.png")

    return channel_perf