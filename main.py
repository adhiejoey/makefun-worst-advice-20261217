ENTRY = (
    "'Take the shortcut, the app doesn't know this street' — 47 minutes, "
    "one flooded alley, and a rating that still hasn't forgiven me."
)


def emit() -> None:
    print(ENTRY)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    assert len(ENTRY) == 130
    emit()
