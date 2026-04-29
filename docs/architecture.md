# 系统架构说明

ResearchGuard Agent 采用多 Agent 流水线架构。

## 核心模块

- `orchestrator.py`：负责调用各个 Agent 并汇总结果
- `structure_agent.py`：检查章节结构和关键部分完整性
- `citation_agent.py`：检查正文引用和参考文献编号
- `evidence_agent.py`：判断结论性表述是否具备数据/实验支撑
- `style_agent.py`：识别空泛表达、长句和重复词
- `defense_agent.py`：根据风险点生成答辩问答
- `report_writer.py`：生成 Markdown、HTML、JSON 报告
