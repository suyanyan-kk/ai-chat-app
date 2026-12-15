import unittest

from app.agent.graph.knowledge_routing import (
    should_use_knowledge_search,
)


class KnowledgeRoutingTest(unittest.TestCase):
    def test_normal_questions_use_knowledge_search_by_default(self):
        questions = [
            "这个项目的部署流程是什么？",
            "认证模块是怎么设计的？",
            "总结一下系统架构",
        ]

        for question in questions:
            with self.subTest(question=question):
                self.assertTrue(
                    should_use_knowledge_search(question)
                )

    def test_small_talk_skips_knowledge_search(self):
        for question in ["你好", "谢谢！", "你是谁？"]:
            with self.subTest(question=question):
                self.assertFalse(
                    should_use_knowledge_search(question)
                )

    def test_local_tool_requests_skip_knowledge_search(self):
        questions = [
            "上海今天天气怎么样？",
            "现在几点？",
            "帮我计算 12 * 8",
            "100 / 4 等于多少？",
        ]

        for question in questions:
            with self.subTest(question=question):
                self.assertFalse(
                    should_use_knowledge_search(question)
                )

    def test_explicit_knowledge_prefix_has_highest_policy_priority(self):
        questions = [
            "知识库：文档里记录的上海天气是什么？",
            "知识库里的上海天气记录是什么？",
            "根据上传文档计算总数",
        ]

        for question in questions:
            with self.subTest(question=question):
                self.assertTrue(
                    should_use_knowledge_search(question)
                )

    def test_empty_or_invalid_input_skips_knowledge_search(self):
        for question in ["", "   ", None]:
            with self.subTest(question=question):
                self.assertFalse(
                    should_use_knowledge_search(question)
                )


if __name__ == "__main__":
    unittest.main()
