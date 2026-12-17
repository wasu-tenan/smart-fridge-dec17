"""Write the smart fridge group-chat line to /output/entry.txt."""

import os

# Angle: the fridge as deadpan family reporter — exact 2 AM inventory
# (half onion, 3 eggs, mystery Tupperware) in the first clause, then the
# twist held to the final words: none of it has become a snack yet.
# Revision check: "Family update" frames it as a group-chat post, "lit"
# is what a fridge actually does, and "yet" leaves the door open for a
# fifth visit — the joke stays warm, never shaming, in one sentence.
# Final text unchanged after revision; only this reasoning was added.
ENTRY = (
    "Family update, 2 AM door-open #4: I have lit the same half onion, "
    "3 eggs, and mystery Tupperware four times, and they have not "
    "become a snack yet."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # Local test fallback when /output is not writable.
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
