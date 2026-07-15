import pandas as pd
from sentence_transformers import SentenceTransformer, InputExample, losses
from torch.utils.data import DataLoader

# Load training data
data = pd.read_csv("training_data.csv")

print("Training data loaded successfully!")
print(data)

# Load pre-trained AI model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Prepare training examples
train_examples = []

for _, row in data.iterrows():
    example = InputExample(
        texts=[
            str(row["resume_text"]),
            str(row["job_description"])
        ],
        label=float(row["label"])
    )

    train_examples.append(example)

# Create DataLoader
train_dataloader = DataLoader(
    train_examples,
    shuffle=True,
    batch_size=4
)

# Training loss
train_loss = losses.CosineSimilarityLoss(model)

print("AI training started...")

# Train the model
model.fit(
    train_objectives=[
        (train_dataloader, train_loss)
    ],
    epochs=5,
    warmup_steps=10,
    show_progress_bar=True
)

# Save trained model
model.save_pretrained("trained_resume_model")

print("Training completed!")
print("Model saved in: trained_resume_model")