import pandas as pd

df = pd.read_csv(r"C:\Users\aletf\Downloads\project social media\Social-media-engagement\data\raw\social_media_performance.csv")


print(df.head())
print(df.info())


df = df.dropna()


df['post_datetime'] = pd.to_datetime(df['post_datetime'])

df['engagement_rate'] = (df['likes'] + df['comments'] + df['shares']) / df['impressions']