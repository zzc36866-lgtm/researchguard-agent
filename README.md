# ResearchGuard Agent

面向论文、课程项目报告和答辩材料的 **多 Agent 审阅系统**。系统可以对 Markdown 文档进行结构审查、引用一致性检查、证据充分性分析、表述风险识别，并自动生成修改计划和答辩问答清单。

> 默认使用规则引擎完成离线演示；也预留 LLM Adapter 接口，后续可接入 GPT、Claude、DeepSeek、MiMo 等模型。

## 项目亮点

- 多 Agent 协作：Structure Agent、Citation Agent、Evidence Agent、Style Agent、Defense Agent
- 长链工作流：文档读取 → 结构解析 → 风险诊断 → 报告生成 → 答辩问题生成
- 可解释输出：每个问题都包含严重级别、原因、建议和证据位置
- 本地可复现：无需 API Key 即可运行 demo
- 可扩展：可将规则 Agent 替换为 LLM Agent

## 快速开始

```bash
python run.py --input data/sample_thesis.md --output outputs --html
```

运行后打开：

```text
outputs/audit_report.html
```

## 输出文件

```text
outputs/
├── audit_report.md
├── audit_report.html
├── revision_plan.md
├── defense_qa.md
├── agent_trace.json
└── run_log.txt
```

## 适用场景

本科毕业论文初稿审阅、课程设计报告质量检查、项目文档规范化、答辩材料准备。
