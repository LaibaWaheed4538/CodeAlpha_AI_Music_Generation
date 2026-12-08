# AI Music Generation 🎵

## Project Overview
This project uses Deep Learning and an LSTM (Long Short-Term Memory) neural network to generate new music sequences from MIDI data.

The model learns musical patterns from existing MIDI files and generates new music. The generated music is saved in MIDI and WAV audio formats.

## Technologies Used
- Python
- TensorFlow
- Keras
- NumPy
- Music21
- Pretty MIDI
- FluidSynth
- SoundFile

## Dataset
This project uses the MAESTRO MIDI dataset.

Dataset source: https://magenta.withgoogle.com/datasets/maestro

The dataset contains MIDI recordings used to train the music generation model.

## Project Features
- Downloads and prepares MIDI dataset.
- Extracts musical notes from MIDI files.
- Preprocesses note sequences.
- Trains an LSTM deep learning model.
- Generates new musical sequences.
- Saves generated music as MIDI.
- Converts MIDI music into WAV audio.

## Project Structure

```text
Code Alpha T3 internship/
│
├── data/
│   └── maestro/
│
├── processed/
│   ├── notes.pkl
│   └── note_mapping.pkl
│
├── generated/
│   ├── ai_music.mid
│   └── ai_music.wav
│
├── fluidsynth-v2.6.3-win10-x64-cpp11/
│
├── download_dataset.py
├── preprocess.py
├── train_model.py
├── generate_music.py
├── music_model.keras
└── README.md
```

## How to Run

### 1. Install Required Libraries

```bash
pip install tensorflow music21 pretty_midi numpy matplotlib soundfile pyfluidsynth
```

### 2. Download Dataset

```bash
python download_dataset.py
```

### 3. Preprocess MIDI Files

```bash
python preprocess.py
```

### 4. Train the Model

```bash
python train_model.py
```

### 5. Generate Music

```bash
python generate_music.py
```

## Output
The generated music is saved in the `generated` folder:

- `ai_music.mid` – MIDI music file.
- `ai_music.wav` – Audio version of generated music.

## Author
CodeAlpha Internship – Task 3

## License
The MAESTRO dataset is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0. Please follow its terms when using or redistributing the dataset.
