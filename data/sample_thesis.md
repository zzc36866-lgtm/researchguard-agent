# 基于 AI Agent 的课程项目文档审阅系统设计与实现

## 摘要

随着生成式人工智能工具在学习和开发场景中的普及，学生和开发者越来越依赖 AI 辅助完成文档整理、代码解释和答辩准备等任务。本文设计并实现了一个基于多 Agent 协作的课程项目文档审阅系统，系统能够对项目报告进行结构检查、引用一致性分析、证据充分性评估和答辩问题生成。实验结果表明，该系统能够在一定程度上提升文档修改效率，并帮助用户发现很多方面的问题。

## 引言

课程设计和毕业论文通常要求学生同时完成系统实现、报告撰写和答辩说明。由于时间有限，很多项目存在结构不完整、说明不清晰、引用格式不统一、实验结论缺少数据支撑等问题。近年来，大语言模型在文本生成、代码理解和推理规划方面表现较好，为自动化文档审阅提供了新的可能性[1]。

## 系统设计

本文系统采用 Planner Agent、Structure Agent、Citation Agent、Evidence Agent、Style Agent 和 Defense Agent 协同工作。Planner Agent 负责读取文档并拆分任务；Structure Agent 检查章节完整性；Citation Agent 检查引用编号；Evidence Agent 分析结论和证据关系；Style Agent 识别表达风险；Defense Agent 根据问题生成答辩问答。

系统整体流程包括输入解析、任务分发、问题检测、报告生成和人工复核。系统通过规则引擎完成基础判断，并预留 LLM Adapter 用于后续接入 GPT、Claude、DeepSeek 和 MiMo 等模型。

## 方法实现

系统使用 Python 实现，核心模块包括 orchestrator、agents、report_writer 和 utils。每个 Agent 都继承统一接口，接收文档文本和章节列表，输出 Finding 对象。Finding 对象包含 Agent 名称、严重级别、问题标题、证据位置和修改建议。该设计可以方便后续扩展更多 Agent，也可以替换为基于大模型的语义分析方法。

## 实验结果

在示例报告测试中，系统能够识别章节缺失、引用不足、证据不足、长句和空泛表达等问题。系统生成的报告包括问题清单、修改建议和答辩问题。该系统明显提升了文档检查效率，输出结果较为理想。

## 结论

本文实现了一个轻量级多 Agent 文档审阅系统。系统可以帮助用户快速发现课程项目报告中的结构、引用、证据和表达问题。后续将进一步接入真实大模型，并增加 PDF 和 DOCX 文件解析能力。

## 参考文献

[1] Brown T, Mann B, Ryder N, et al. Language Models are Few-Shot Learners. 2020.
[2] Yao S, Zhao J, Yu D, et al. ReAct: Synergizing Reasoning and Acting in Language Models. 2023.
[4] OpenAI. GPT-4 Technical Report. 2023.
