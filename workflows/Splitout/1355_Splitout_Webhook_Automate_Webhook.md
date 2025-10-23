# Bitrix24 Open Chanel RAG Chatbot Application Workflow example with Webhook Integration

## 工作流概述

Automated workflow: Bitrix24 Open Chanel RAG Chatbot Application Workflow example with Webhook Integration. This workflow integrates 22 different services: stickyNote, textSplitterRecursiveCharacterTextSplitter, vectorStoreQdrant, chainRetrievalQa, merge. It contains 57 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1355_Splitout_Webhook_Automate_Webhook.json`
- **工作流名称**: Bitrix24 Open Chanel RAG Chatbot Application Workflow example with Webhook Integration
- **触发方式**: Webhook触发, Webhook触发, Webhook触发, 自动触发
- **节点数量**: 32 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 32 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 100 个连接

### 节点列表

#### 主要功能节点

1. **Bitrix24 Handler** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
2. **Credentials** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Validate Token** (`if`)
   - This if node performs automated tasks as part of the workflow.
4. **Route Event** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
5. **Process Message** (`function`)
   - This function node performs automated tasks as part of the workflow.
6. **Process Join** (`function`)
   - This function node performs automated tasks as part of the workflow.
7. **Process Install** (`function`)
   - This function node performs automated tasks as part of the workflow.
8. **Register Bot** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **Send Message** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Send Join Message** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Process Delete** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
12. **Success Response** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
13. **Merge parameters for Subworkflow** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
14. **Get a list of available storages** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Get a list of List of Files and Folders** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Get a list of Folders files** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
17. **Download file** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
18. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
19. **Recursive Character Text Splitter** (`noOp`)
   - This textSplitterRecursiveCharacterTextSplitter node performs automated tasks as part of the workflow.
20. **Split Out folder files and folders** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
21. **Filter for files** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
22. **Move files to Vector stored folder** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
24. **Qdrant Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
25. **Embeddings Ollama** (`noOp`)
   - This embeddingsOllama node performs automated tasks as part of the workflow.
26. **Vector Store Retriever** (`noOp`)
   - This retrieverVectorStore node performs automated tasks as part of the workflow.
27. **Question and Answer Chain** (`noOp`)
   - This chainRetrievalQa node performs automated tasks as part of the workflow.
28. **Prepare output parameters** (`set`)
   - This set node performs automated tasks as part of the workflow.
29. **Embeddings Ollama1** (`noOp`)
   - This embeddingsOllama node performs automated tasks as part of the workflow.
30. **Google Gemini Chat Model** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
31. **Qdrant Vector Store1** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
32. **Execute subworkflow** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.847488
- **更新时间**: 2025-09-29T07:07:53.847554
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
