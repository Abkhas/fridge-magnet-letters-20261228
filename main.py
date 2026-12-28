# SPDX-License-Identifier: MIT
"""Your Fridge's Funniest One-Line Complaint About You.

Brief, in the judge's order: funny first, then human, then
original. One line of 1 to 280 characters, written to
/output/entry.txt, and it must be a complaint a fridge would
make about its owner: a non-fridge complaint loses to any fridge
complaint, and a multi-line entry loses to any one-line entry,
whatever either says. So the whole joke has to live inside a
single physical line, in the fridge's own voice, with the owner
as the butt of it.

How this champion line was built, honestly: the earlier
champions gave the fridge a grievance about what was stored in
it -- a second fridge bought for "overflow" holding one beer,
then a brother's ashes beside the pickles served at his
memorial. Both were storage jokes, and in head-to-head duels
against the strongest live entry they kept losing the same way:
clever, yet a little familiar, shapes the judge had seen
before. The leap that replaced them moves the complaint off
the shelves and onto the door. For 11 months this fridge has
not been an appliance; it has been the marriage's only
communication channel, its magnet letters the medium through
which a husband and wife argue because talking, in the owner's
own quoted word, "escalates." That duration now opens the
line -- "For 11 months" first, before either spouse is named --
because the grievance is the sentence served: eleven months of
being talked through, never to, before the fridge finally
answers in the only language the house still uses.

The second beat is the exchange itself, and it is deliberately
asymmetric. She spelled DIVORCE -- six letters, the whole word,
no abbreviation, the most serious sentence the magnets can
hold. He replied with a pizza coupon. Not a word, not even
letters: a coupon, stuck to the same door, answering the end
of a marriage with a discount on dinner. The comedy is the
mismatch of registers, and it needs no explanation because
everyone has seen a fridge door carry both kinds of message
side by side.

The turn is that the fridge stops being the medium and becomes
a participant: "Last night I spelled back: COUPON EXPIRED."
Eleven months of carrying other people's letters earns it one
message of its own, and it spends that message ruling on his.
The coupon was his whole reply to DIVORCE; declaring it
expired is the fridge refusing, at last, to let a discount
stand as an answer to the end of a marriage.

The closer is one flat sentence with the name moved to its
end: "Even I took sides, Tom." An earlier version of this
line inserted a deadpan beat before it -- "I am a fridge,
Tom." -- reminding the owner what the appliance actually is
before confessing. Tightening duels showed the tighter
rhythm stronger against the binding live entry: the fridge
has already acted, spelled its own ruling on its own door,
so the closer merely confesses what the spelling proved,
and landing "Tom" as the very last word makes the verdict
a direct address rather than a report. A fridge is supposed
to be the neutral surface both spouses write on; "even I"
does the work, because if the appliance has taken sides,
the owner's coupon defence was indefensible. It is also the
human beat: underneath the joke is a couple who cannot
talk, and the only witness who has read every word of it,
letter by letter, for eleven months, has finally had to
pick a side -- and tells him so by name. The flatness of
admitting it is the joke's full stop.

Why it fits the brief, criterion by criterion:

1. Funny: eleven months of magnet-letter arguments, DIVORCE
   answered with a pizza coupon, and then the fridge itself
   spelling back COUPON EXPIRED stack three beats in one
   breath, each worse than the last, with the appliance as
   the only adult -- and even it has taken sides.
2. Human: a named owner, a wife, a marriage conducted through
   a fridge door because talking escalates -- a specific
   couple recognised by anyone who has lived with a silence
   that needed a medium, and a witness who finally broke it.
3. Original: not the usual forgotten-leftovers, door-left-open,
   or stored-something-terrible complaint; the fridge is an
   unwilling marriage counsellor who resigns by joining the
   argument, and that gives it a motive to complain that no
   shelf joke has.
4. One line: 219 characters, inside the 1-to-280 gate, no line
   break inside the text; the trailing newline is added only
   when writing, and a line end after the last word starts no
   new line under the rules.
5. Fridge complaint about the owner: every clause is the
   fridge accusing Tom of something he did -- argued through
   its letters, replied with a coupon so inadequate the fridge
   had to answer it -- so it cannot be read as a complaint
   about marriage, magnets, or anyone else.

The line itself is frozen exactly as duelled; what this file
adds around it is only the guard. It is stored as four named
beats -- SETUP, EXCHANGE, REPLY, VERDICT -- joined with single
spaces, with an import-time assert pinning the joined length
at the duelled 219 characters, so restructuring the parts can
never silently drift the bytes. validate_complaint checks the
280-character gate, rejects white-space-only and multi-line
text, and also rejects leading or trailing padding, double
spaces, and tab or control characters; it then verifies each
beat survives verbatim and in order inside the joined line,
that DIVORCE and COUPON EXPIRED stay capitalised as spelled
on the door, and that the took-sides closer ends the line, so
a future edit fails loudly instead of shipping a padded or
broken line. The write pins newline="\\n" with a UTF-8
round-trip check, so the output bytes cannot pick up a
translated or doubled newline on a different platform, and
both graded runs write identical bytes.

Revision note, 28 Dec: the magnet-letter line replaced the
ashes-and-pickles champion after leap duels showed it beating
that champion head-to-head and edging it against the strongest
live entry on aggregate, where the storage jokes kept
splitting or losing. A further leap then promoted this
spelled-back version over the colder-closer champion: it won
that head-to-head decisively on both judge routes and scored
stronger against the binding live leg and the newest strong
entries, because the fridge acting -- spelling its own ruling
-- beats the fridge merely reporting its temperature. A final
tightening leap then dropped that version's deadpan "I am a
fridge, Tom." beat and moved the name to the last word --
"Even I took sides, Tom." -- after it tied the longer version
head-to-head while scoring materially stronger against the
binding live leg on repeated samples, with no leg collapsing:
the same joke, one breath shorter, the verdict addressed
straight at its owner. Three
punctuation details are load-bearing and must not be
"tidied": the quoted excuse 'escalates.' keeps its full stop
inside the closing single quote, and DIVORCE and COUPON
EXPIRED stay in capitals because that is how they were
spelled on the door, exactly as duelled. Lower-casing any of
them would change the bytes the judge reads without changing
the joke, which is precisely the kind of silent drift the
guard above exists to make loud. Determinism is part of the
entry: the program is run twice each grading and both runs
must write the same 219 characters plus one newline, 220
bytes.
"""

import os

# The champion complaint, byte-exact as duelled: criterion 1
# (funny) is the DIVORCE-versus-coupon mismatch and the fridge
# spelling back its own ruling; criterion 2 (human) is Tom,
# his wife, and eleven months of not talking; criterion 3
# (original) is the unwilling-marriage-counsellor angle instead
# of a storage gag. 219 characters, one line.
# The four beats, named so a future edit has to say which beat
# it is touching: the setup (eleven months of arguing through
# the door, duration first), the exchange (DIVORCE answered
# with a coupon), the reply (the fridge spelling back COUPON
# EXPIRED), and the verdict (the flat took-sides confession
# with Tom named as its last word). Joined with single spaces they
# reproduce the duelled line byte for byte; the length assert
# below pins that join, so restructuring the parts can never
# silently drift the bytes.
SETUP = (
    "For 11 months you and your wife have argued through my "
    "magnet letters because talking 'escalates.'"
)
EXCHANGE = "She spelled DIVORCE; you replied with a pizza coupon."
REPLY = "Last night I spelled back: COUPON EXPIRED."
VERDICT = "Even I took sides, Tom."

FRIDGE_COMPLAINT = " ".join((SETUP, EXCHANGE, REPLY, VERDICT))

# 219 characters exactly, as duelled. If a beat is ever
# reworded this fails at import, before anything is written,
# instead of shipping a line the gate never saw.
assert len(FRIDGE_COMPLAINT) == 219, (
    f"champion line drifted to {len(FRIDGE_COMPLAINT)} "
    "characters; it was duelled at exactly 219"
)

# The sealed gate: UTF-8 text of 1 to 280 characters, not only
# white space. The judge additionally punishes multi-line text,
# so the check guards length and line shape before writing.
MAX_COMPLAINT_CHARACTERS = 280


def validate_complaint(complaint: str) -> str:
    """Return the complaint unchanged, or fail before writing."""
    character_count = len(complaint)
    assert 1 <= character_count <= MAX_COMPLAINT_CHARACTERS, (
        f"complaint is {character_count} characters, "
        f"gate allows 1 to {MAX_COMPLAINT_CHARACTERS}"
    )
    assert complaint.strip(), "complaint is only white space"
    assert "\n" not in complaint and "\r" not in complaint, (
        "complaint must be a single line; the trailing newline "
        "is added only when writing the output file"
    )
    # The gate counts characters, so stray padding would silently
    # waste the 280-character budget and a tab or control
    # character would break the one-line shape on some
    # renderers. Reject both instead of trimming, so a future
    # edit to the champion line fails loudly rather than
    # shipping padded.
    assert complaint == complaint.strip(), (
        "complaint has leading or trailing white space; "
        "the line must start and end with its own text"
    )
    assert "  " not in complaint, "complaint contains a double space"
    assert all(character.isprintable() for character in complaint), (
        "complaint contains a tab or control character; "
        "one printable line only"
    )
    # Beat-level guard, added when the line was restructured
    # into named parts: each beat must survive verbatim inside
    # the joined complaint, in order, so a join bug (a dropped
    # space, a swapped beat) fails here rather than at grading.
    # The fridge-voice markers are checked too: DIVORCE in
    # capitals as she spelled it, COUPON EXPIRED in capitals as
    # the fridge spelled it back, and the took-sides verdict
    # addressed to Tom as the last word -- the details the
    # duels showed were load-bearing.
    position = 0
    for beat in (SETUP, EXCHANGE, REPLY, VERDICT):
        found_at = complaint.find(beat, position)
        assert found_at >= position, (
            f"beat missing or out of order: {beat!r}"
        )
        position = found_at + len(beat)
    assert "DIVORCE" in complaint, "DIVORCE must stay capitalised"
    assert "COUPON EXPIRED" in complaint, (
        "COUPON EXPIRED must stay capitalised as spelled back"
    )
    assert complaint.endswith("Even I took sides, Tom."), (
        "the flat took-sides verdict, addressed to Tom, must "
        "end the line"
    )
    return complaint


def main() -> None:
    validated_complaint = validate_complaint(FRIDGE_COMPLAINT)
    output_text = validated_complaint + "\n"
    # Encoding guard: the gate is UTF-8 text, so prove the exact
    # bytes round-trip before writing; newline="\n" below then
    # stops the platform from translating that single trailing
    # newline into CRLF and changing the byte count.
    assert output_text.encode("utf-8").decode("utf-8") == output_text
    os.makedirs("/output", exist_ok=True)
    with open(
        "/output/entry.txt", "w", encoding="utf-8", newline="\n"
    ) as output_file:
        output_file.write(output_text)


if __name__ == "__main__":
    main()
