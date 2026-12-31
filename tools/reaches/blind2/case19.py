import sys
from concurrent.futures import ProcessPoolExecutor, wait


class CorruptTile(Exception):
    pass


def render_tile(tile):
    index, pixels = tile
    if any(p < 0 or p > 255 for p in pixels):
        raise CorruptTile(f"tile {index} has out-of-range pixels")
    return index, sum(pixels) // len(pixels)


def main():
    pixel = 128 if sys.argv[1] == "ok" else 999
    tiles = [(0, [10, 20, 30]), (1, [pixel, 40, 50])]
    failures = []
    means = {}

    def collect(future):
        error = future.exception()
        if error is None:
            index, mean = future.result()
            means[index] = mean
        else:
            failures.append(error)

    with ProcessPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(render_tile, tile) for tile in tiles]
        for future in futures:
            future.add_done_callback(collect)
        wait(futures)

    if failures:
        for error in failures:
            print(f"render failed: {error}", file=sys.stderr)
        sys.exit(1)
    with open("mosaic.txt", "a") as fh:
        fh.write(f"mosaic {sorted(means.items())}\n")
    print("DONE")


if __name__ == "__main__":
    main()
