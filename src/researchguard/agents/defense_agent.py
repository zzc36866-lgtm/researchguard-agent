from researchguard.models import DefenseQuestion

class DefenseAgent:
    name = "DefenseAgent"

    def run(self, findings):
        qs = []
        for f in findings[:8]:
            if f.severity in {"high", "medium"}:
                qs.append(DefenseQuestion(f"如果老师问：{f.title}，你准备如何解释？", f"可以先承认当前版本的限制，再说明改进路径：{f.suggestion}", f.title))
        if not qs:
            qs.append(DefenseQuestion("你的系统或论文最核心的创新点是什么？", "建议从问题痛点、方法流程、实验验证和工程实现四个角度回答。", "general"))
        return qs
