def extract_headings(text):

    lines = text.split("\n")

    headings = []

    for line in lines:

        clean = line.strip()

        if (
            len(clean.split()) < 8
            and len(clean) > 3
        ):
            headings.append(clean)

    return headings[:20]