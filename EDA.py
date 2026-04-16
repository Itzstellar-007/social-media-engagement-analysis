import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\aletf\Downloads\project social media\Social-media-engagement\data\raw\social_media_performance.csv")
df['post_datetime'] = pd.to_datetime(df['post_datetime'])
df.groupby('post_datetime')['engagement_rate'].mean().plot()
plt.show()