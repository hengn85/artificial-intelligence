# Evolutionary and Adversarial Search

Two notebook-based experiments: melody reconstruction via genetic algorithms and a Checkers agent using adversarial game-tree search.

## Melody Reconstruction

[Genetic/Genetic.ipynb](Genetic/Genetic.ipynb) contains windowed FFT frequency extraction, a genetic algorithm, frequency-sequence comparison and audio synthesis. The archived notebook includes its original design discussion and recorded plot.

Dependencies: NumPy, Matplotlib, librosa, soundfile, SciPy, Jupyter.

Run from `Genetic/`. The original notebook selects `musics/fur_elise_target.wav` by default. Supply an authorized WAV at the expected path or adapt the input path locally. The original target and generated music recordings are not redistributed because their rights were not established.

## Checkers with Minimax

[MiniMax/MiniMax.ipynb](MiniMax/MiniMax.ipynb) implements plain Minimax and alpha–beta pruning on a supplied game engine, with comparison utilities and a Pygame interface. Run from `MiniMax/` with Pygame, Matplotlib and Jupyter installed. GUI experiments require a desktop display.

The original code cells are retained, and the student identifier is removed from notebook markdown. Course-provided assets and scaffolding remain subject to redistribution permission. No new benchmark runs were performed.
