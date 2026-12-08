
import pickle
import numpy as np
import tensorflow as tf
import pretty_midi
import os
import random

print("Loading trained music model...")

model = tf.keras.models.load_model("music_model.keras")

with open("processed/note_mapping.pkl", "rb") as file:
    note_to_number, number_to_note = pickle.load(file)

print("Model loaded successfully!")

print("Loading note sequences...")

with open("processed/notes.pkl", "rb") as file:
    note_sequences = pickle.load(file)

valid_sequences = [
    sequence for sequence in note_sequences
    if len(sequence) >= 50
]

seed_sequence = random.choice(valid_sequences)

seed_notes = seed_sequence[:50]

input_sequence = [
    note_to_number[note] for note in seed_notes
]

generated_notes = seed_notes.copy()

print("Generating new music...")

for i in range(200):

    X = np.array(input_sequence, dtype=np.float32)

    X = X / len(note_to_number)

    X = X.reshape(1, 50, 1)

    prediction = model.predict(X, verbose=0)[0]

    predicted_number = np.random.choice(
        len(prediction),
        p=prediction
    )

    predicted_note = number_to_note[predicted_number]

    generated_notes.append(predicted_note)

    input_sequence.append(predicted_number)

    input_sequence = input_sequence[-50:]

print("Music generation complete!")

print("Creating MIDI file...")

midi = pretty_midi.PrettyMIDI()

instrument = pretty_midi.Instrument(program=0)

time = 0.0

for note_number in generated_notes:

    note = pretty_midi.Note(
        velocity=90,
        pitch=int(note_number),
        start=time,
        end=time + 0.4
    )

    instrument.notes.append(note)

    time += 0.4

midi.instruments.append(instrument)

os.makedirs("generated", exist_ok=True)

midi.write("generated/ai_music.mid")

print("MIDI file saved!")

print("Converting MIDI to WAV audio...")

midi_audio = midi.fluidsynth()

import soundfile as sf

sf.write(
    "generated/ai_music.wav",
    midi_audio,
    44100
)

print("Audio file saved!")
print("Generated music is ready!")
