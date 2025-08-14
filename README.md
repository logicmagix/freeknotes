## License

FreekNotes is licensed under the GNU General Public License v3.0 or later.  
See the [LICENSE](./LICENSE) file for full details.

# FREEKNOTES

**A frequency to notes conversion tool.** 
Part of the [Tide42](https://github.com/logicmagix/Tide42) ecosystem — a modular terminal IDE for command-line enthusiasts.

## About FreekNotes

FreekNotes is a lightweight command-line utility for musicians, sound engineers, and developers who need to quickly map audio frequencies to their closest musical note.
It uses a simple matching algorithm with tolerance handling to identify exact matches or the nearest note and indicates whether the frequency is above or below the target.

## Features

- s
- Exact note matching — Recognizes standard A440-based tuning.
- Nearest note detection — Finds the closest pitch when an exact match isn't possible.
- Octave-aware — Calculates and adjusts for different octaves automatically.

- Error tolerance — Matches frequencies within a configurable tolerance range.
- Clear feedback — Tells you whether your input frequency is above or below the nearest note and by how many Hz.
- Tide42 integration — Can run standalone or as a Tide42 module.

## Installation

git clone https://github.com/logicmagix/freeknotes.git
cd /FreekNotes
./install.sh

## Screenshots

### FreekNotes Interface
![FreekNotes_Logo](Screenshots/Screenshot.png)

## Usage

Simply type freeknotes




