"""One-line excuse a Wi-Fi router gives for dropping your call (<=160 chars).

Candidates drafted and judged against the brief (on-subject first, then
surprise, a believable router voice, and a crisp punchline):
 1. "Sorry, I dropped your call - your ex was about to say something honest
    and I panicked." Funny, but barely a router speaking.
 2. "I didn't drop your call; I saw the microwave, the baby monitor, and
    47 tabs, and chose peace." Router-ish, but the list blurs the punch.
 3. "Your call didn't drop, it buffered - I'm a router, not a marriage
    counselor." Decent voice, punchline a bit familiar.
 4. "Sorry, I dropped you: the microwave started gossiping on my channel
    and I had to hear the rest." On-subject (2.4 GHz interference is real),
    surprising, and the router sounds like a nosy roommate.
 5. "I cut your call because the printer connected and immediately started
    telling everyone your password." Specific, but the router is a bystander.
 6. "Blame the neighbor's router - we're in a custody battle over channel 6
    and your call was collateral." Strong router voice, slightly wordy.
 7. "I dropped your call to reboot my self-esteem; even my blinking light
    needed a moment." Cute, but generic gadget humor.
 8. "Your voice froze, so I assumed you were buffering emotionally and hung
    up to give you space." Sweet, not really an excuse.
 9. "Sorry, a firmware update chose that exact moment to ask if I was
    'still watching' your call." Good surprise, streaming joke more than
    router voice.
10. "I didn't lose signal, I lost patience - you've been 'almost done' for
    forty minutes." Crisp, but any device could say it.

Winner: candidate 4 - the only one where the excuse could come from no one
but a router, and the microwave-on-my-channel detail makes the drop feel
both technically true and personally petty.
Revision pass: swapped "I had to hear the rest" for "frankly, it was
getting juicy" so the last words land the joke instead of explaining it,
and opened with a flat "Sorry," for the deadpan router voice.
"""

import os

# Final entry below is exactly 110 characters on one line, within the 160 limit.
ENTRY = (
    "Sorry, I dropped your call - the microwave started gossiping "
    "on my channel, and frankly, it was getting juicy."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
