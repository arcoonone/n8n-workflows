# Manualtrigger Workflow

## 工作流概述

Automated workflow: Manualtrigger Workflow. This workflow integrates 19 different services: stickyNote, airtable, merge, outputParserAutofixing, executeWorkflow. It contains 63 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0780_Splitout_Filter_Process_Webhook.json`
- **工作流名称**: Manualtrigger Workflow
- **触发方式**: 手动触发, 自动触发
- **节点数量**: 35 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 35 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 54 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Filter** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
3. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
4. **Perplexity** (`noOp`)
   - This lmChatOpenRouter node performs automated tasks as part of the workflow.
5. **Filter1** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
6. **Extract Structured Data ** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
7. **Research URL** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
8. **Extract URL** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
9. **Merge Extracted Data** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
10. **Split TC Articles** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
11. **TC HTML Parser** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
12. **Split VB Articles** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
13. **VB HTML Parser** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
14. **Venturebeat (VB)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Techcrunch (TC)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Claude 3.5 Sonnet** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
17. **Claude 3.5 Haiku** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
18. **Collect Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **Airtable** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: create
20. **Auto-fixing Output Parser** (`noOp`)
   - This outputParserAutofixing node performs automated tasks as part of the workflow.
21. **Extract Structured JSON ** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
22. **Prompts** (`set`)
   - This set node performs automated tasks as part of the workflow.
23. **Deep Research** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
24. **Pick data (Perplexity)** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Pick data (jina)** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **When Executed by Another Workflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
27. **JINA Deep Search** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
28. **Write Results to Airtable** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: create
29. **Extract Structured Data** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
30. **Route to Deep Research** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
31. **Parse TC XML** (`xml`)
   - This xml node performs automated tasks as part of the workflow.
32. **Parse VB XML** (`xml`)
   - This xml node performs automated tasks as part of the workflow.
33. **Claude  3.5 Sonnet** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
34. **Get Funding Article HTML for scraping (TC)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
35. **Get Funding Article HTML for scraping (VB)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.

## 工作流配置

- **时区**: UTC
- **执行超时**: 3600秒
- **失败重试**: ✅ 启用
  - 重试次数: 3

## 使用说明

### 前置要求

1. 确保已安装 n8n 工作流自动化工具
2. 配置所需的集成服务凭证
3. 检查并更新工作流中的环境变量

### 配置步骤

1. **导入工作流**: 将此 JSON 文件导入到 n8n 中
2. **配置凭证**: 为所有集成节点配置相应的 API 凭证
3. **测试执行**: 在测试模式下运行工作流，验证各节点功能
4. **激活工作流**: 确认无误后激活工作流投入使用

### 注意事项

- 请确保所有 API 凭证已正确配置
- 建议先在测试环境中验证工作流
- 定期检查工作流执行日志，及时发现问题
- 根据实际需求调整节点参数和连接逻辑

## 元数据

- **创建时间**: 2025-09-29T07:07:53.173953
- **更新时间**: 2025-09-29T07:07:53.173964
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
