"""Run with Python 3.9 or newer. No external packages or network calls."""

from agency import Frame, Phase, Route, WaterReading, advance, observe_water


def main() -> None:
    print("In her company  /  Synthetic interaction examples")
    print("\n1. Is Black being carried?")
    phase = Phase.IDLE
    script = [
        ("Black holds F alone", Frame(held=True)),
        ("SiuSik reaches", Frame(starts_reach=True)),
        ("Support without F", Frame(support=True)),
        ("Support and F", Frame(support=True, held=True)),
        ("Black releases F", Frame(support=True)),
        ("Still above ground", Frame()),
        ("Ground confirmed", Frame(grounded=True)),
    ]
    for index, (label, frame) in enumerate(script, start=1):
        phase = advance(phase, frame)
        print(f"  {index}  {label:<24}  {phase.value}")

    print("\n   Try the same lift with F held throughout:")
    for label, frame in (
        ("SiuSik continues", Frame(held=True, support=True)),
        ("SiuSik withdraws", Frame(held=True, support=True, withdrawn=True)),
    ):
        print(f"     {label:<24} {advance(Phase.CARRYING, frame).value}")

    print("\n2. Can a cancelled approach start itself again?")
    route = Route()
    route.request(1)
    route.stop(1)
    print(f"  Replay request 1 accepted  {route.request(1)}")
    print(f"  Fresh request 2 accepted   {route.request(2)}")

    print("\n3. What changed at the river?")
    before = WaterReading(wave_cm=2.0, level_cm=4.0)
    after = WaterReading(wave_cm=1.0, level_cm=4.0)
    if observe_water(before, None) is None:
        print("  No second reading  unknown")
    report = observe_water(before, after, black_visible=True, motion="still")
    if report is not None:
        print(f"  Waves calmed       {report.waves_calmed}")
        print(f"  Level changed      {report.level_changed}")
        print(f"  Black's motion     {report.black_motion}")
        print(f"  Cause of motion    {report.cause}")


if __name__ == "__main__":
    main()
