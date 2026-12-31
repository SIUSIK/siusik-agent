import unittest
from feedback import Attempt, Moment, Receipt, remember

class FeedbackTests(unittest.TestCase):
    def setUp(self):
        self.then = Moment(7, "Lift the cup, then set it down.", "doorstep")
        self.sent = (Attempt(7, "lift", True), Attempt(7, "set down", False))

    def test_partial(self):
        self.assertEqual(remember(self.then, self.sent, (Receipt(7, "lift", True),)),
                         (self.then, (("lift","confirmed"), ("set down","not sent"))))

    def test_old_ticket_cannot_confirm_a_new_action(self):
        receipts = (Receipt(6,"lift",True), Receipt(7,"unrelated",True))
        self.assertEqual(remember(self.then, self.sent, receipts)[1][0][1], "unknown")

    def test_failure_does_not_create_retry(self):
        self.assertEqual(remember(self.then, self.sent[:1], (Receipt(7,"lift",False),))[1],
                         (("lift","failed"),))

    def test_conflicting_evidence(self):
        r = (Receipt(7,"lift",True), Receipt(7,"lift",False), Receipt(7,"set down",True))
        self.assertEqual([v for k,v in remember(self.then,self.sent,r)[1]], ["conflict"]*2)

    def test_observation_has_no_implied_action(self):
        now = Moment(8, "Light on the windowsill.", "courtyard")
        self.assertEqual(remember(now, self.sent, ()), (now, ()))
        self.assertEqual(self.then.cat_place, "doorstep")

    def test_duplicate_step_needs_its_own_id(self):
        with self.assertRaises(ValueError):
            remember(self.then, self.sent * 2, ())
