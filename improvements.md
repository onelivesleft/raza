# Raza UX improvements

## Make other small turned text readable

The tax count now has a chip of its own, but commander names and deck counts are still small and dim, and players often read them sideways or upside down. Set a minimum size and contrast for any text that faces a seat.

## Tone down the gold surface's shine

The gold part's bright white patches and yellow streak look like a rendering glitch and wash out that corner of the part. Softening the gold's core polish, its key light and its white strip's pearl sheen made no visible difference in the snapshots, so the patches come from somewhere else in the gold surface (`part_shade` in `frames.rain`): find which term makes them before changing it. Soften and narrow it so the surface still reads as metal without a white patch.
