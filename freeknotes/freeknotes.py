#! /usr/bin/env python3

from .utils.get_value import get_value


def print_splash():
    splash = r"""

███████╗██████╗ ███████╗███████╗██╗  ██╗███╗   ██╗ ██████╗ ████████╗███████╗███████╗
██╔════╝██╔══██╗██╔════╝██╔════╝██║ ██╔╝████╗  ██║██╔═══██╗╚══██╔══╝██╔════╝██╔════╝
█████╗  ██████╔╝█████╗  █████╗  █████╔╝ ██╔██╗ ██║██║   ██║   ██║   █████╗  ███████╗
██╔══╝  ██╔══██╗██╔══╝  ██╔══╝  ██╔═██╗ ██║╚██╗██║██║   ██║   ██║   ██╔══╝  ╚════██║
██║     ██║  ██║███████╗███████╗██║  ██╗██║ ╚████║╚██████╔╝   ██║   ███████╗███████║
╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝    ╚═╝   ╚══════╝╚══════╝
                                  FreekNotes                                             
                        Frequency to Note Conversion Tool                                                                   
"""
    print(splash)
    

def print_border(char="=", width=80):
    """Prints a border of the given character and width."""
    print(char * width)


def print_header(title, width=80):
    """Prints a centered header with a border, supporting multi-line titles."""
    print_border()
    lines = title.split("\n")  # Split the title into multiple lines
    for line in lines:
        print(f"{line.center(width)}")  # Center each line
    print_border()


def print_author(title, width=80):
    """Prints author and release information"""
    print_border()
    print(f"{title.center(width)}")
    print_border()


# Define program resources
HEADER_1 = "header_1"
HEADER_2 = "header_2"
AUTHOR = "author"


resources = {
    "default": {
        HEADER_1: "Welcome to the FreekNotes Frequency Conversion Tool\nFreekNotes",
        HEADER_2: "Converts frequencies into corresponding notes.",
        AUTHOR: "Pavle Džakula, 2025, GPLv3",
    },
}


def show_headers():
    print_splash()
    print_header(resources["default"][HEADER_1], width=80)
    print_header(resources["default"][HEADER_2], width=80)
    print_author(resources["default"][AUTHOR])
    print_border()


FREQUENCIES = {
    # Octave 3
    130.81: "C3",
    138.59: "C#3/Db3",
    146.83: "D3",
    155.56: "D#3/Eb3",
    164.81: "E3",
    174.61: "F3",
    185.00: "F#3/Gb3",
    196.00: "G3",
    207.65: "G#3/Ab3",
    220.00: "A3",
    233.08: "A#3/Bb3",
    246.94: "B3",
    # Octave 4
    261.63: "C4",
    277.18: "C#4/Db4",
    293.66: "D4",
    311.13: "D#4/Eb4",
    329.63: "E4",
    349.23: "F4",
    369.99: "F#4/Gb4",
    392.00: "G4",
    415.30: "G#4/Ab4",
    440.00: "A4",
    466.16: "A#4/Bb4",
    493.88: "B4",
    # Octave 5
    523.25: "C5",
    554.37: "C#5/Db5",
    587.33: "D5",
    622.25: "D#5/Eb5",
    659.25: "E5",
    698.46: "F5",
    739.99: "F#5/Gb5",
    783.99: "G5",
    830.61: "G#5/Ab5",
    880.00: "A5",
    932.33: "A#5/Bb5",
    987.77: "B5",
}


def classify_freq(freq):
    for key, note in FREQUENCIES.items():
        if abs(key - freq) <= 1:
            return note
    return None


def classify_freq2(freq, octave):
    BASE_OCTAVE = 4
    delta_octave = octave - BASE_OCTAVE
    multiplier = 2**delta_octave
    for key, note in FREQUENCIES.items():
        tolerance = key * 0.02
        freq_oct = key * multiplier
        if abs(freq_oct - freq) <= tolerance:
            return note.replace("4", str(octave))
    return None


def find_octave(freq):
    if freq <= 0:
        raise ValueError("Frequency must be positive.")
    BASE_OCTAVE = 4
    min_freq_oct4 = min(FREQUENCIES.keys())
    max_freq_oct4 = max(FREQUENCIES.keys())
    if freq < min_freq_oct4:
        octave = BASE_OCTAVE
        while freq < min_freq_oct4 and octave > 0:
            octave -= 1
            min_freq_oct4 /= 2
        return octave
    elif freq > max_freq_oct4:
        octave = BASE_OCTAVE
        while freq > max_freq_oct4 and octave < 8:
            octave += 1
            max_freq_oct4 *= 2
        return octave
    return BASE_OCTAVE


def calc_note_dist(freq):
    best_freq = min(FREQUENCIES.keys(), key=lambda f: abs(f - freq))
    min_dist = abs(best_freq - freq)
    return min_dist, best_freq


def is_too_low(freq, best_freq):
    return freq < best_freq


def below_or_above(low):
    return "below" if low else "above"


def make_report():
    print("\n--- Notes & Frequencies ---")
    for note, freq in FREQUENCIES.items():
        print(f"{note}: {freq} Hz")
    print("30 * -\n")


def main():
    show_headers()
    prompt = (
        "Accepted frequencies are between 100 and 1000\n"
        "Enter the desired frequency to find the closest corresponding note\n"
        "(or 'q' to quit, 'r' for report):\t"
    )
    while True:
        raw = get_value(prompt, convert_type=str).strip().lower()

        if raw == "q":
            print("Goodbye!")
            break
        if raw == "r":
            make_report()
            continue

        try:
            freq = float(raw)
            if not (100.0 <= freq <= 1000.0):
                raise ValueError("Frequency out of range.")
        except ValueError as e:
            print(f"Error: {e}")
            continue

        octave = find_octave(freq)
        note = classify_freq(freq)
        if note is None:
            min_dist, best_freq = calc_note_dist(freq)
            note = classify_freq2(best_freq, octave)
            low = is_too_low(freq, best_freq)
            print(f"The nearest note to {freq}Hz is {note}, {below_or_above(low)} by {min_dist:.2f}Hz.")
        else:
            print(f"The frequency {freq}Hz corresponds exactly to the note {note}.")



if __name__ == "__main__":
    main()
