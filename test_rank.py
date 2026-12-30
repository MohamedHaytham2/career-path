import unittest

from kb import ROLES, SKILLS
from profiles import EVAL
from rank import evaluate, score_roles


class KnowledgeBaseTest(unittest.TestCase):
    def test_every_role_uses_known_skills(self):
        for key, (label, weights) in ROLES.items():
            for skill in weights:
                self.assertIn(skill, SKILLS, f"{key} uses unknown skill {skill}")

    def test_every_skill_has_an_arabic_label(self):
        for skill, label in SKILLS.items():
            self.assertTrue(label.strip(), skill)

    def test_every_role_has_a_skill_weighted_three(self):
        for key, (label, weights) in ROLES.items():
            self.assertIn(3, weights.values(), key)


class RankingTest(unittest.TestCase):
    def test_ranked_list_covers_every_role_and_is_sorted(self):
        rows = score_roles(["python", "sql"])
        self.assertEqual(len(rows), len(ROLES))
        scores = [r["score"] for r in rows]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_no_skills_scores_zero_everywhere(self):
        rows = score_roles([])
        self.assertTrue(all(r["score"] == 0 for r in rows))

    def test_unknown_skills_are_ignored(self):
        with_unknown = score_roles(["python", "juggling"])
        without = score_roles(["python"])
        self.assertEqual([r["key"] for r in with_unknown], [r["key"] for r in without])

    def test_missing_skills_are_the_ones_the_role_wants(self):
        top = score_roles(["sql"])[0]
        self.assertNotIn("sql", top["missing"])

    def test_backend_beats_design_for_a_python_sql_profile(self):
        ranked = [r["key"] for r in score_roles(["python", "sql", "docker"])]
        self.assertLess(ranked.index("backend"), ranked.index("designer"))


class EvaluationTest(unittest.TestCase):
    def test_the_evaluation_set_is_written_and_covered(self):
        self.assertGreaterEqual(len(EVAL), 20)
        for skills, expected in EVAL:
            self.assertIn(expected, ROLES)

    def test_top3_is_at_least_top1(self):
        result = evaluate()
        self.assertGreaterEqual(result["top3"], result["top1"])
        self.assertEqual(result["profiles"], len(EVAL))


if __name__ == "__main__":
    unittest.main()
