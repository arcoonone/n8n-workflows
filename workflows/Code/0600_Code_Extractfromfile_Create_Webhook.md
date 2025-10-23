# Manualtrigger Workflow

## 工作流概述

Automated workflow: Manualtrigger Workflow. This workflow integrates 31 different services: convertToFile, stickyNote, textSplitterRecursiveCharacterTextSplitter, airtable, vectorStoreQdrant. It contains 65 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0600_Code_Extractfromfile_Create_Webhook.json`
- **工作流名称**: Manualtrigger Workflow
- **触发方式**: 手动触发, 自动触发, 自动触发
- **节点数量**: 39 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Airtable Tool**
- **Airtable Trigger**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 39 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 36 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Sort Pages** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
3. **Split PDF into Images** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Extract Zip File** (`compression`)
   - This compression node performs automated tasks as part of the workflow.
5. **Images To List** (`code`)
   - This code node performs automated tasks as part of the workflow.
6. **Resize Images For AI** (`editImage`)
   - This editImage node performs automated tasks as part of the workflow.
   - 操作: resize
7. **Combine All Pages** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
8. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
9. **Recursive Character Text Splitter** (`noOp`)
   - This textSplitterRecursiveCharacterTextSplitter node performs automated tasks as part of the workflow.
10. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
11. **OpenAI Chat Model2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
12. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
13. **Delete Existing Vectors** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
14. **Continue With Pages Only** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
15. **Update Pitchdecks Table** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: upsert
16. **Search Pending Rows** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
17. **Get Row** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Prequisites Met** (`if`)
   - This if node performs automated tasks as part of the workflow.
19. **Execute Workflow** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
20. **No Operation, do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
21. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
22. **Extract from File** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: binaryToPropery
23. **Convert to File** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toBinary
24. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
25. **Vector Store Tool** (`noOp`)
   - This toolVectorStore node performs automated tasks as part of the workflow.
26. **OpenAI Chat Model3** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
27. **Embeddings OpenAI1** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
28. **OpenAI Chat Model4** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
29. **Generate Report** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
30. **Download Deck From Airtable** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
31. **Airtable Trigger For Pending Rows** (`airtableTrigger`)
   - This airtableTrigger node performs automated tasks as part of the workflow.
32. **Transcribe to Markdown** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
33. **Identify Companies In Question** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
34. **Qdrant Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
35. **Ask Questions About Pitchdecks** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
36. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
37. **Check Pitch Deck Exists** (`airtableTool`)
   - This airtableTool node performs automated tasks as part of the workflow.
   - 操作: search
38. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
39. **Pitchdecks Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:42.628641
- **更新时间**: 2025-09-29T07:07:42.628653
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
