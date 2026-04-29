import json
import html
from collections import Counter

class ReportWriter:
    def __init__(self, output_dir):
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def _counter(self, result):
        return Counter(f.severity for f in result.findings)

    def write_markdown_report(self, result):
        c = self._counter(result)
        lines = [
            "# ResearchGuard Agent 审阅报告", "",
            f"- 文档名称：`{result.document_name}`",
            f"- 估算字数：{result.word_count}",
            f"- 检测章节数：{len(result.sections)}",
            f"- 问题总数：{len(result.findings)}",
            f"- 高风险：{c.get('high', 0)}",
            f"- 中风险：{c.get('medium', 0)}",
            f"- 低风险：{c.get('low', 0)}", "",
            "## 章节识别结果", ""
        ]
        lines += [f"- {s}" for s in result.sections] + ["", "## 主要问题清单", ""]
        for i, f in enumerate(result.findings, 1):
            lines += [
                f"### {i}. [{f.severity.upper()}] {f.title}", "",
                f"- Agent：{f.agent}",
                f"- 位置：{f.location}",
                f"- 证据：{f.evidence}",
                f"- 建议：{f.suggestion}", ""
            ]
        p = self.output_dir / "audit_report.md"
        p.write_text("\n".join(lines), encoding="utf-8")
        return p

    def write_revision_plan(self, result):
        order = {"high": 1, "medium": 2, "low": 3}
        lines = ["# 修改计划", "", "| 优先级 | 问题 | 建议动作 |", "| --- | --- | --- |"]
        for f in sorted(result.findings, key=lambda x: order.get(x.severity, 9)):
            lines.append(f"| {f.severity} | {f.title} | {f.suggestion} |")
        p = self.output_dir / "revision_plan.md"
        p.write_text("\n".join(lines), encoding="utf-8")
        return p

    def write_defense_qa(self, result):
        lines = ["# 答辩问答准备清单", ""]
        for i, q in enumerate(result.defense_questions, 1):
            lines += [f"## Q{i}. {q.question}", "", f"**回答提示：** {q.answer_hint}", "", f"关联问题：{q.related_finding}", ""]
        p = self.output_dir / "defense_qa.md"
        p.write_text("\n".join(lines), encoding="utf-8")
        return p

    def write_trace(self, result):
        p = self.output_dir / "agent_trace.json"
        p.write_text(json.dumps(result.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
        return p

    def write_html_report(self, result):
        c = self._counter(result)
        metrics = "".join([
            f'<div class="metric"><strong>{v}</strong><span>{k}</span></div>'
            for k, v in [("Sections", len(result.sections)), ("Findings", len(result.findings)), ("High Risk", c.get("high", 0)), ("Defense Q&A", len(result.defense_questions))]
        ])
        section_items = "".join([f"<li>{html.escape(s)}</li>" for s in result.sections])
        finding_items = "".join([
            f'<article class="finding {html.escape(f.severity)}"><div class="badge">{html.escape(f.severity.upper())}</div><h3>{html.escape(f.title)}</h3><p><b>Agent:</b> {html.escape(f.agent)} · <b>Location:</b> {html.escape(f.location)}</p><p><b>Evidence:</b> {html.escape(f.evidence)}</p><p><b>Suggestion:</b> {html.escape(f.suggestion)}</p></article>'
            for f in result.findings
        ])
        question_items = "".join([
            f"<li><b>{html.escape(q.question)}</b><br><span>{html.escape(q.answer_hint)}</span></li>"
            for q in result.defense_questions
        ])
        trace_items = "".join([
            f"<li><b>{html.escape(str(t.get('agent')))}</b> completed · {html.escape(str(t))}</li>"
            for t in result.trace
        ])
        css = """
        body{margin:0;background:#f6f7fb;color:#101828;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Microsoft YaHei',sans-serif}
        header{padding:36px 48px;background:linear-gradient(135deg,#111827,#1d4ed8);color:white}
        header h1{margin:0 0 8px;font-size:38px}
        main{max-width:1180px;margin:28px auto;padding:0 24px 48px}
        .metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:22px}
        .metric,section{background:white;border:1px solid #eaecf0;border-radius:18px;padding:24px;margin:18px 0;box-shadow:0 8px 22px rgba(15,23,42,.05)}
        .metric strong{display:block;font-size:34px;color:#2563eb}
        .finding{border:1px solid #eaecf0;border-radius:14px;padding:16px;margin:14px 0}
        .badge{display:inline-block;border-radius:999px;padding:4px 10px;font-size:12px;font-weight:700}
        .high .badge{color:#dc2626;background:#fee2e2}.medium .badge{color:#d97706;background:#ffedd5}.low .badge{color:#16a34a;background:#dcfce7}
        ul{line-height:1.8}.footer{color:#667085;text-align:center;padding:20px}
        """
        content = f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>ResearchGuard Agent Report</title><style>{css}</style></head>
<body><header><h1>ResearchGuard Agent</h1><p>Multi-agent academic/project document review report · {html.escape(result.document_name)}</p></header>
<main><div class="metrics">{metrics}</div>
<section><h2>Project Summary</h2><p>系统已完成结构审查、引用一致性检查、证据充分性分析、表述风险识别与答辩问答生成。</p><p><b>Estimated words:</b> {result.word_count}</p></section>
<section><h2>Detected Sections</h2><ul>{section_items}</ul></section>
<section><h2>Key Findings</h2>{finding_items}</section>
<section><h2>Defense Q&A Suggestions</h2><ul>{question_items}</ul></section>
<section><h2>Agent Trace</h2><ul>{trace_items}</ul></section>
</main><div class="footer">Generated by ResearchGuard Agent multi-agent workflow</div></body></html>"""
        p = self.output_dir / "audit_report.html"
        p.write_text(content, encoding="utf-8")
        return p
