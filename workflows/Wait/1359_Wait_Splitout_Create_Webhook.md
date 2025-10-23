# Manualtrigger Workflow

## 工作流概述

Automated workflow: Manualtrigger Workflow. This workflow integrates 22 different services: stickyNote, embeddingsMistralCloud, textSplitterRecursiveCharacterTextSplitter, vectorStoreQdrant, switch. It contains 48 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1359_Wait_Splitout_Create_Webhook.json`
- **工作流名称**: Manualtrigger Workflow
- **触发方式**: 手动触发, 自动触发
- **节点数量**: 31 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 31 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 38 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Embeddings Mistral Cloud** (`noOp`)
   - This embeddingsMistralCloud node performs automated tasks as part of the workflow.
3. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
4. **Recursive Character Text Splitter** (`noOp`)
   - This textSplitterRecursiveCharacterTextSplitter node performs automated tasks as part of the workflow.
5. **Get Tax Code Zip File** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Extract Zip Files** (`compression`)
   - This compression node performs automated tasks as part of the workflow.
7. **Files as Items** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
8. **Extract PDF Contents** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: pdf
9. **Extract From Chapter** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Map To Sections** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
12. **Get Mistral Embeddings** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **Content Chunking @ 50k Chars** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Split Out Chunks** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
15. **For Each Section...** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
16. **Sections To List** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
17. **Only Valid Sections** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
18. **Use Qdrant Search API1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
19. **Use Qdrant Scroll API** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
20. **Get Search Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **Qdrant Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
22. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
23. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
24. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
25. **Window Buffer Memory1** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
26. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
27. **1sec** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
28. **Ask Tool** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
29. **Search Tool** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
30. **Switch** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
31. **Get Ask Response** (`set`)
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

- **创建时间**: 2025-09-29T07:07:59.128042
- **更新时间**: 2025-09-29T07:07:59.128081
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
