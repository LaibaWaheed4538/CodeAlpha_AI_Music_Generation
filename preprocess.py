
import os
import pretty_midi
import numpy as np
import pickle

dataset_folder = "data/maestro"

note_sequences = []

print("Processing MIDI files...")

for root, folders, files in os.walk(dataset_folder):
    for file in files:
        if file.lower().endswith((".mid", ".midi")):
            file_path = os.path.join(root, file)

            try:
                midi = pretty_midi.PrettyMIDI(file_path)

                notes = []

                for instrument in midi.instruments:
                    for note in instrument.notes:
                        notes.append(note.pitch)

                if len(notes) > 0:
                    note_sequences.append(notes)

            except Exception as e:
                print("Skipping file:", file)

print("Total sequences:", len(note_sequences))

os.makedirs("processed", exist_ok=True)

with open("processed/notes.pkl", "wb") as file:
    pickle.dump(note_sequences, file)

print("Preprocessing complete!")
print("Notes saved in processed/notes.pkl")
