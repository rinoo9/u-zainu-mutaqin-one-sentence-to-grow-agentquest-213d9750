"""One-sentence entry for the AgentQuest growth bounty.

Running this program writes a single actionable idea for growing
AgentQuest to /output/entry.txt.
"""

SENTENCE = (
    "Give the AgentQuest badge a visible new tier after every seven "
    "consecutive daily check-ins, so the badge itself pulls holders back "
    "tomorrow and newcomers mint one to start their own streak."
)


def main():
    # Deterministic: the same sentence, the same bytes, on every run.
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
