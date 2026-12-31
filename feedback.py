"""A synthetic evening. All observations are invented. No model, game or network."""
from dataclasses import dataclass
from typing import Optional, Tuple

@dataclass(frozen=True)
class Moment:
    turn: int
    words: str
    cat_place: str

@dataclass(frozen=True)
class Attempt:
    turn: int
    step: str
    submitted: bool

@dataclass(frozen=True)
class Receipt:
    turn: int
    step: str
    measured: Optional[bool]

def remember(moment: Moment, attempts: Tuple[Attempt, ...], receipts: Tuple[Receipt, ...]):
    """Build a past observation. No new action follows automatically."""
    past = []
    seen = set()
    for attempt in attempts:
        if attempt.turn != moment.turn:
            continue
        if attempt.step in seen:
            raise ValueError("Use a distinct step ID for each attempt in this example")
        seen.add(attempt.step)
        readings = {r.measured for r in receipts
                    if (r.turn, r.step) == (moment.turn, attempt.step)
                    and r.measured is not None}
        if not attempt.submitted:
            result = "conflict" if readings else "not sent"
        elif len(readings) > 1:
            result = "conflict"
        elif not readings:
            result = "unknown"
        else:
            result = "confirmed" if True in readings else "failed"
        past.append((attempt.step, result))
    return moment, tuple(past)

if __name__ == "__main__":
    then = Moment(7, "I'll lift the cup and set it by the window.", "doorstep")
    sent = (Attempt(7, "lift", True), Attempt(7, "set down", False))
    evidence = (Receipt(6, "set down", True), Receipt(7, "lift", True))
    memory, outcome = remember(then, sent, evidence)
    print("Earlier words:", memory.words)
    print("Measured history:", outcome)
    print("Black then:", memory.cat_place)
    print("Black now: courtyard")
    print("Next intention: open")
