"""Public examples use synthetic inputs. No game binaries or recordings."""

import unittest

from agency import Frame, Phase, Route, WaterReading, advance, observe_water


class ContactTests(unittest.TestCase):
    def test_player_alone_cannot_command_a_lift(self):
        self.assertEqual(advance(Phase.IDLE, Frame(held=True, support=True)), Phase.IDLE)

    def test_reach_is_not_a_lift(self):
        self.assertEqual(advance(Phase.IDLE, Frame(starts_reach=True)), Phase.REACHING)

    def test_both_player_signal_and_support_are_needed(self):
        for held in [False, True]:
            for support in [False, True]:
                with self.subTest(held=held, support=support):
                    frame = Frame(held=held, support=support)
                    expected = Phase.CARRYING if held and support else Phase.REACHING
                    self.assertEqual(advance(Phase.REACHING, frame), expected)

    def test_departure_cancels_even_with_signal(self):
        f = Frame(held=True, support=True, departing=True)
        self.assertEqual(advance(Phase.REACHING, f), Phase.IDLE)

    def test_stable_lift_continues(self):
        self.assertEqual(advance(Phase.CARRYING, Frame(held=True, support=True)), Phase.CARRYING)

    def test_release_starts_lowering_before_landing(self):
        phase = advance(Phase.CARRYING, Frame(support=True))
        self.assertEqual(phase, Phase.LOWERING)
        self.assertEqual(advance(phase, Frame(held=True, support=True)), Phase.LOWERING)
        self.assertEqual(advance(phase, Frame(grounded=True)), Phase.IDLE)

    def test_held_signal_cannot_restart_a_lift_after_siusik_withdraws(self):
        held = Frame(held=True, support=True)
        phase = advance(Phase.CARRYING, Frame(held=True, support=True, withdrawn=True))
        self.assertEqual(phase, Phase.LOWERING)
        phase = advance(phase, held)
        self.assertEqual(phase, Phase.LOWERING)
        phase = advance(phase, Frame(held=True, support=True, grounded=True))
        self.assertEqual(phase, Phase.IDLE)
        self.assertEqual(advance(phase, held), Phase.IDLE)

    def test_lost_support_or_either_actor_withdrawing_starts_lowering(self):
        for frame in (Frame(held=True), Frame(held=True, support=True, withdrawn=True),
                      Frame(held=True, support=True, departing=True)):
            with self.subTest(frame=frame):
                self.assertEqual(advance(Phase.CARRYING, frame), Phase.LOWERING)


class RouteTests(unittest.TestCase):
    def test_stopped_route_needs_fresh_request(self):
        route = Route()
        self.assertTrue(route.request(4))
        self.assertTrue(route.stop(4))
        self.assertFalse(route.request(4))
        self.assertFalse(route.request(3))
        self.assertFalse(route.moving)
        self.assertTrue(route.request(5))
        self.assertTrue(route.moving)

    def test_late_cancellation_does_not_stop_new_movement(self):
        route = Route()
        route.request(1)
        route.request(2)
        self.assertFalse(route.stop(1))
        self.assertTrue(route.moving)


class EvidenceTests(unittest.TestCase):
    def test_no_measurement_is_unknown(self):
        self.assertIsNone(observe_water(WaterReading(2, 4), None))

    def test_stillness_does_not_explain_itself(self):
        r = observe_water(WaterReading(2, 4), WaterReading(1, 4), black_visible=True, motion="still")
        self.assertTrue(r.waves_calmed)
        self.assertFalse(r.level_changed)
        self.assertEqual(r.black_motion, "still")
        self.assertEqual(r.cause, "unknown")

    def test_offscreen_motion_is_omitted(self):
        r = observe_water(WaterReading(2, 4), WaterReading(2, 5), motion="walking")
        self.assertIsNone(r.black_motion)
        self.assertTrue(r.level_changed)
        self.assertFalse(r.waves_calmed)

    def test_invalid_readings_are_rejected(self):
        for value in (float("inf"), float("nan"), -1):
            with self.assertRaises(ValueError):
                WaterReading(value, 0)


if __name__ == "__main__":
    unittest.main()
