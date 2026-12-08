
import pickle
import random
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout

print("Loading processed music data...")

with open("processed/notes.pkl", "rb") as file:
    note_sequences = pickle.load(file)

all_notes = []

for sequence in note_sequences:
    all_notes.extend(sequence)

unique_notes = sorted(set(all_notes))

note_to_number = {note: i for i, note in enumerate(unique_notes)}
number_to_note = {i: note for i, note in enumerate(unique_notes)}

print("Total notes:", len(all_notes))
print("Unique notes:", len(unique_notes))

sequence_length = 50
max_training_examples = 120000

print("Preparing note sequences...")

encoded_sequences = []

for sequence in note_sequences:
    encoded = np.array(
        [note_to_number[note] for note in sequence],
        dtype=np.int16
    )

    if len(encoded) > sequence_length:
        encoded_sequences.append(encoded)

print("Creating limited training examples...")

X = np.zeros(
    (max_training_examples, sequence_length, 1),
    dtype=np.float32
)

y = np.zeros(
    max_training_examples,
    dtype=np.int32
)

for i in range(max_training_examples):

    sequence = random.choice(encoded_sequences)

    start = random.randint(
        0,
        len(sequence) - sequence_length - 1
    )

    input_notes = sequence[start:start + sequence_length]
    output_note = sequence[start + sequence_length]

    X[i, :, 0] = input_notes / len(unique_notes)
    y[i] = output_note

print("Training examples:", len(X))
print("Building LSTM model...")

model = Sequential([
    LSTM(64, input_shape=(sequence_length, 1)),
    Dropout(0.2),
    Dense(len(unique_notes), activation="softmax")
])

model.compile(
    loss="sparse_categorical_crossentropy",
    optimizer="adam"
)

print("Starting model training...")

model.fit(
    X,
    y,
    epochs=10,
    batch_size=64
)

model.save("music_model.keras")

with open("processed/note_mapping.pkl", "wb") as file:
    pickle.dump(
        (note_to_number, number_to_note),
        file
    )

print("Training complete!")
print("Model saved as music_model.keras")
