# Manualtrigger Workflow

## 工作流概述

Automated workflow: Manualtrigger Workflow. This workflow integrates 26 different services: stickyNote, textSplitterRecursiveCharacterTextSplitter, vectorStoreQdrant, switch, executeWorkflow. It contains 113 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1293_Wait_Splitout_Automation_Webhook.json`
- **工作流名称**: Manualtrigger Workflow
- **触发方式**: 手动触发, 自动触发
- **节点数量**: 77 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Sheets**

## 工作流结构

- **功能节点**: 77 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 39 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Web Search For API Schema** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Scrape Webpage Contents** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Results to List** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
5. **Recursive Character Text Splitter1** (`noOp`)
   - This textSplitterRecursiveCharacterTextSplitter node performs automated tasks as part of the workflow.
6. **Content Chunking @ 50k Chars** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Split Out Chunks** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
8. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
9. **Set Embedding Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
11. **Execution Data** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
12. **EventRouter** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
13. **Google Gemini Chat Model** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
14. **Successful Runs** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
15. **For Each Document...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
16. **Embeddings Google Gemini** (`noOp`)
   - This embeddingsGoogleGemini node performs automated tasks as part of the workflow.
17. **Store Document Embeddings** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
18. **Embeddings Google Gemini1** (`noOp`)
   - This embeddingsGoogleGemini node performs automated tasks as part of the workflow.
19. **Google Gemini Chat Model1** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
20. **Extract API Operations** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
21. **Search in Relevant Docs** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
22. **Wait** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
23. **Remove Dupes** (`removeDuplicates`)
   - This removeDuplicates node performs automated tasks as part of the workflow.
24. **Filter Results** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
25. **Research** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
26. **Has Results?** (`if`)
   - This if node performs automated tasks as part of the workflow.
27. **Response Empty** (`set`)
   - This set node performs automated tasks as part of the workflow.
28. **Response OK** (`set`)
   - This set node performs automated tasks as part of the workflow.
29. **Combine Docs** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
30. **Template to List** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
31. **Query Templates** (`set`)
   - This set node performs automated tasks as part of the workflow.
32. **Google Gemini Chat Model2** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
33. **For Each Template...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
34. **Query & Docs** (`set`)
   - This set node performs automated tasks as part of the workflow.
35. **Identify Service Products** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
36. **Extract API Templates** (`set`)
   - This set node performs automated tasks as part of the workflow.
37. **Embeddings Google Gemini2** (`noOp`)
   - This embeddingsGoogleGemini node performs automated tasks as part of the workflow.
38. **Search in Relevant Docs1** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
39. **Combine Docs1** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
40. **Query & Docs1** (`set`)
   - This set node performs automated tasks as part of the workflow.
41. **For Each Template...1** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
42. **Merge Lists** (`code`)
   - This code node performs automated tasks as part of the workflow.
43. **Remove Duplicates** (`removeDuplicates`)
   - This removeDuplicates node performs automated tasks as part of the workflow.
44. **Append Row** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
45. **Response OK1** (`set`)
   - This set node performs automated tasks as part of the workflow.
46. **Has Operations?** (`if`)
   - This if node performs automated tasks as part of the workflow.
47. **Response Empty1** (`set`)
   - This set node performs automated tasks as part of the workflow.
48. **Research Pending** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
49. **Research Result** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
50. **Extract Pending** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
51. **Research Event** (`set`)
   - This set node performs automated tasks as part of the workflow.
52. **Extract Event** (`set`)
   - This set node performs automated tasks as part of the workflow.
53. **Extract** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
54. **Extract Result** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
55. **Get API Operations** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
56. **Contruct JSON Schema** (`code`)
   - This code node performs automated tasks as part of the workflow.
57. **Upload to Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: createFromText
58. **Set Upload Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
59. **Response OK2** (`set`)
   - This set node performs automated tasks as part of the workflow.
60. **Generate Event** (`set`)
   - This set node performs automated tasks as part of the workflow.
61. **Generate Pending** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
62. **Generate** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
63. **Generate Result** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
64. **Get All Extract** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
65. **Get All Research** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
66. **For Each Research...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
67. **For Each Extract...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
68. **Wait1** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
69. **All Research Done?** (`if`)
   - This if node performs automated tasks as part of the workflow.
70. **All Extract Done?** (`if`)
   - This if node performs automated tasks as part of the workflow.
71. **Get All Generate** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
72. **All Generate Done?** (`if`)
   - This if node performs automated tasks as part of the workflow.
73. **For Each Generate...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
74. **Wait2** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
75. **Has Results?1** (`if`)
   - This if node performs automated tasks as part of the workflow.
76. **Has Results?3** (`if`)
   - This if node performs automated tasks as part of the workflow.
77. **Response No API Docs** (`set`)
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

- **创建时间**: 2025-09-29T07:07:59.110023
- **更新时间**: 2025-09-29T07:07:59.110039
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
