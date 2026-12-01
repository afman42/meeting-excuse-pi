"""Write one deterministic meeting excuse to the requested output directory."""

import os


def main():
    text = (
        "I can't make the meeting. My toddler told the plumber "
        "\"the last one is still in the wall,\" and now I have to answer questions."
    )
    assert 1 <= len(text) <= 140
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as entry:
        entry.write(text)


if __name__ == '__main__':
    main()
