# One-Star Review, Written by the Cat

Entry for the make.fun bounty
[u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91):
a program that writes one one-star review, in the voice of a house cat,
of its owner's work-from-home setup.

`main.py` (Python 3.13, standard library only) writes the review to
`/output/entry.txt` — honouring `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR`, looping over every staged `*.in` file, and writing
the same deterministic text on every run:

> One star. His 'quick Zoom call' lasted four hours. I chewed the
> charger in protest and got blamed for the Wi-Fi. Unbelievable.

126 characters, 22 words. The cat's grievance: a four-hour "quick" call;
the punchline: blamed for the Wi-Fi after chewing the charger in protest.
