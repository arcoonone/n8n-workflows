# Embeddingsopenai Workflow

## 工作流概述

Automated workflow: Embeddingsopenai Workflow. This workflow integrates 19 different services: stickyNote, textSplitterRecursiveCharacterTextSplitter, vectorStoreQdrant, lmChatOpenAi, executeWorkflow. It contains 55 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1678_Splitout_Code_Automation_Webhook.json`
- **工作流名称**: Embeddingsopenai Workflow
- **触发方式**: 自动触发, 手动触发
- **节点数量**: 30 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Sheets**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 30 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 34 个连接

### 节点列表

#### 主要功能节点

1. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
2. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
3. **Convert to Question Answer Pairs** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Recursive Character Text Splitter** (`noOp`)
   - This textSplitterRecursiveCharacterTextSplitter node performs automated tasks as part of the workflow.
5. **Get Survey Results** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
6. **Get Survey Headers** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
7. **Extract Questions** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Questions to List** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
9. **Find All Answers** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Get Payload of Points** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Clusters To List** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
12. **Set Variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
14. **Prep Output For Export** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Export To Sheets** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
16. **Export To Sheets1** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
17. **For Each Question...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
18. **Trigger Insights** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
19. **Prep Values For Trigger** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
21. **Create Insights Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: create
22. **Prep Values For Export** (`set`)
   - This set node performs automated tasks as part of the workflow.
23. **QA Pairs to List** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
24. **Has Clusters?** (`if`)
   - This if node performs automated tasks as part of the workflow.
25. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
26. **Get Sheet Details** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
27. **Only Clusters With 3+ points** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
28. **Apply K-means Clustering Algorithm** (`code`)
   - This code node performs automated tasks as part of the workflow.
29. **Qdrant Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
30. **Survey Insights Agent** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:54.300339
- **更新时间**: 2025-09-29T07:07:54.300355
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
