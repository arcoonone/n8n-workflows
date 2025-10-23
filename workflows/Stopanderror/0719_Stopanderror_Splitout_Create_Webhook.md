# Outputparserstructured Workflow

## 工作流概述

Automated workflow: Outputparserstructured Workflow. This workflow integrates 24 different services: stickyNote, merge, switch, lmChatOpenAi, executeWorkflow. It contains 93 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0719_Stopanderror_Splitout_Create_Webhook.json`
- **工作流名称**: Outputparserstructured Workflow
- **触发方式**: 自动触发, 自动触发
- **节点数量**: 62 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **No Op**
- **Notion**

## 工作流结构

- **功能节点**: 62 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 22 个连接

### 节点列表

#### 主要功能节点

1. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
2. **Set Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
4. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
5. **OpenAI Chat Model2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
6. **Structured Output Parser1** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
7. **On form submission** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
8. **Generate SERP Queries** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
9. **Structured Output Parser2** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
10. **OpenAI Chat Model3** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
11. **Set Initial Query** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **SERP to Items** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
13. **Item Ref** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
14. **Research Goal + Learnings** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Accumulate Results** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **DeepResearch Results** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Results to Items** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
18. **Set Next Queries** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **For Each Query...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
20. **Feedback to Items** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
21. **Ask Clarity Questions** (`form`)
   - This form node performs automated tasks as part of the workflow.
22. **For Each Question...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
23. **DeepResearch Subworkflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
24. **Clarifying Questions** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
25. **End Form** (`form`)
   - This form node performs automated tasks as part of the workflow.
   - 操作: completion
26. **Initiate DeepResearch** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
27. **Execution Data** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
28. **JobType Router** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
29. **OpenAI Chat Model4** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
30. **Get Initial Query** (`set`)
   - This set node performs automated tasks as part of the workflow.
31. **Structured Output Parser4** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
32. **Create Row** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 资源: databasePage
33. **Report Page Generator** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
34. **Is Depth Reached?** (`if`)
   - This if node performs automated tasks as part of the workflow.
35. **Get Research Results** (`set`)
   - This set node performs automated tasks as part of the workflow.
36. **Get Existing Row** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
37. **Set In-Progress** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
38. **Set Done** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
39. **Tags to Items** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
40. **Convert to HTML** (`markdown`)
   - This markdown node performs automated tasks as part of the workflow.
41. **HTML to Array** (`set`)
   - This set node performs automated tasks as part of the workflow.
42. **Notion Block Generator** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
43. **Google Gemini Chat Model** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
44. **Parse JSON blocks** (`set`)
   - This set node performs automated tasks as part of the workflow.
45. **Upload to Notion Page** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
46. **Get Existing Row1** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
47. **DeepResearch Report** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
48. **DeepResearch Learnings** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
49. **Generate Report** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
50. **Generate Learnings** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
51. **Confirmation** (`form`)
   - This form node performs automated tasks as part of the workflow.
52. **Research Request** (`form`)
   - This form node performs automated tasks as part of the workflow.
53. **Valid Blocks** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
54. **Append Blocks** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
55. **URL Sources to Lists** (`code`)
   - This code node performs automated tasks as part of the workflow.
56. **Empty Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
57. **Has Content?** (`if`)
   - This if node performs automated tasks as part of the workflow.
58. **Combine & Send back to Loop** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
59. **For Each Block...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
60. **Valid Results** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
61. **RAG Web Browser** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
62. **Get Markdown + URL** (`set`)
   - This set node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:55.329832
- **更新时间**: 2025-09-29T07:07:55.329850
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
