from surprise import SVD, Dataset, Reader
from surprise.model_selection import train_test_split

# Sample user-resource interaction data (user_id, resource_id, rating)
data = [
    (1, 101, 4), (1, 102, 3), (2, 101, 5), (2, 103, 2), (3, 102, 4)
]
reader = Reader(rating_scale=(1, 5))
dataset = Dataset.load_from_df(pd.DataFrame(data, columns=['user_id', 'resource_id', 'rating']), reader)

# Split into train and test sets
trainset, testset = train_test_split(dataset, test_size=0.2)

# Train a simple SVD model
model = SVD()
model.fit(trainset)

# Function to get recommendations for a user
def get_recommendations(user_id, n=2):
    resources = dataset.df['resource_id'].unique()
    predictions = [(rid, model.predict(user_id, rid).est) for rid in resources]
    predictions.sort(key=lambda x: x[1], reverse=True)
    return [rid for rid, _ in predictions[:n]]