# BambooHR AI-Powered Company Policies and Benefits Chatbot

## 工作流概述

Automated workflow: BambooHR AI-Powered Company Policies and Benefits Chatbot. This workflow integrates 24 different services: stickyNote, textSplitterRecursiveCharacterTextSplitter, outputParserAutofixing, lmChatOpenAi, chatTrigger. It contains 58 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1352_Splitout_Filter_Automate_Triggered.json`
- **工作流名称**: BambooHR AI-Powered Company Policies and Benefits Chatbot
- **触发方式**: 手动触发, 自动触发
- **节点数量**: 39 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Bamboo Hr**
- **No Op**

## 工作流结构

- **功能节点**: 39 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 8 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
3. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
4. **Recursive Character Text Splitter** (`noOp`)
   - This textSplitterRecursiveCharacterTextSplitter node performs automated tasks as part of the workflow.
5. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
6. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
7. **Vector Store Tool** (`noOp`)
   - This toolVectorStore node performs automated tasks as part of the workflow.
8. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
9. **Embeddings OpenAI1** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
10. **Employee Lookup Tool** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
11. **OpenAI Chat Model2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
12. **OpenAI Chat Model3** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
13. **OpenAI Chat Model4** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
14. **Auto-fixing Output Parser** (`noOp`)
   - This outputParserAutofixing node performs automated tasks as part of the workflow.
15. **OpenAI Chat Model5** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
16. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
17. **GET all files** (`bambooHr`)
   - This bambooHr node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: file
18. **Filter out files from undesired categories** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
19. **Split out individual files** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
20. **Filter out non-pdf files** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
21. **Download file from BambooHR** (`bambooHr`)
   - This bambooHr node performs automated tasks as part of the workflow.
   - 操作: download
   - 资源: file
22. **Supabase Vector Store** (`noOp`)
   - This vectorStoreSupabase node performs automated tasks as part of the workflow.
23. **Employee initiates a conversation** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
24. **Supabase Vector Store Retrieval** (`noOp`)
   - This vectorStoreSupabase node performs automated tasks as part of the workflow.
25. **AI-Powered HR Benefits and Company Policies Chatbot** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
26. **Text Classifier** (`noOp`)
   - This textClassifier node performs automated tasks as part of the workflow.
27. **GET all employees** (`bambooHr`)
   - This bambooHr node performs automated tasks as part of the workflow.
   - 操作: getAll
28. **Filter out other employees** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
29. **Stringify employee record for response** (`set`)
   - This set node performs automated tasks as part of the workflow.
30. **GET all employees (second path)** (`bambooHr`)
   - This bambooHr node performs automated tasks as part of the workflow.
   - 操作: getAll
31. **Extract departments** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
32. **Ensure uniqueness in department list** (`set`)
   - This set node performs automated tasks as part of the workflow.
33. **Extract department** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
34. **Retrieve all employees** (`bambooHr`)
   - This bambooHr node performs automated tasks as part of the workflow.
   - 操作: getAll
35. **Filter out other departments** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
36. **Extract relevant employee fields** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
37. **Identify most senior employee** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
38. **Format name for response** (`set`)
   - This set node performs automated tasks as part of the workflow.
39. **HR AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.828319
- **更新时间**: 2025-09-29T07:07:53.828330
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
