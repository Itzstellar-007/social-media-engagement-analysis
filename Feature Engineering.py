import pandas as pd


df = pd.read_csv(r"C:\Users\aletf\Downloads\project social media\Social-media-engagement\data\raw\social_media_performance.csv")


df['post_datetime'] = pd.to_datetime(df['post_datetime'])

df['day_of_week'] = df['post_datetime'].dt.day_name()
df['hour'] = df['post_datetime'].dt.hour

df['day_of_week_encoded'] = df['day_of_week'].astype('category').cat.codes
df['content_type_encoded'] = df['content_type'].astype('category').cat.codes

df.to_csv("processed_data.csv", index=False)

print(df[['post_datetime', 'day_of_week', 'hour']].head())