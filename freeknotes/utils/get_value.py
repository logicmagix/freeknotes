#! /usr/bin/env python3
"""
Get user input with type conversion and optional range validation.

Parameters
----------
prompt : str
    Text to display when asking for input.
convert_type : callable, default=str
    A callable that converts the string (e.g., int, float).
lower : optional
    If provided, numeric lower bound (inclusive by default).
upper : optional
    If provided, numeric upper bound (inclusive by default).
inclusive : bool, default=True
    If True, use inclusive bounds [lower, upper]; otherwise (lower, upper).
"""

from typing import Any, Callable, Optional

def get_value(
    prompt: str,
    *,
    convert_type: Callable = str,
    lower: Optional[float] = None,
    upper: Optional[float] = None,
    inclusive: bool = True,
) -> Any:
    while True:
        text = input(prompt)
        try:
            value = convert_type(text)
        except Exception:
            print(f"Illegal argument: value = {text}. Entered value must be of type: {getattr(convert_type, '__name__', convert_type)}")
            continue

        # Range validation if bounds provided
        if lower is not None or upper is not None:
            try:
                numeric = float(value)
            except Exception:
                print("A numeric value is required to apply bounds.")
                continue

            if inclusive:
                too_low = lower is not None and numeric < float(lower)
                too_high = upper is not None and numeric > float(upper)
            else:
                too_low = lower is not None and numeric <= float(lower)
                too_high = upper is not None and numeric >= float(upper)

            if too_low or too_high:
                lo = f"{lower}" if lower is not None else "-∞"
                hi = f"{upper}" if upper is not None else "∞"
                bracket_l = "[" if inclusive else "("
                bracket_r = "]" if inclusive else ")"
                print(f"Out of range: {numeric}. Expected in {bracket_l}{lo}, {hi}{bracket_r}.")
                continue

        return value


def main():
    prompt = "Enter value:\t"
    value = get_value(prompt, convert_type=int, lower=1, upper=10)
    print(f"Value = {value}.")


if __name__ == "__main__":
    main()
