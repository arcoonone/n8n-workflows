# AI Phone Agent with RetellAI

## 工作流概述

Automated workflow: AI Phone Agent with RetellAI. This workflow integrates 20 different services: stickyNote, vectorStoreQdrant, lmChatOpenAi, chainLlm, documentDefaultDataLoader. It contains 58 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0735_Telegram_GoogleCalendar_Automation_Webhook.json`
- **工作流名称**: AI Phone Agent with RetellAI
- **触发方式**: Webhook触发, Webhook触发, Webhook触发, Webhook触发, 手动触发
- **节点数量**: 29 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Calendar**
- **Google Drive**
- **Http Request**
- **No Op**
- **Telegram**

## 工作流结构

- **功能节点**: 29 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 64 个连接

### 节点列表

#### 主要功能节点

1. **Filter** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
2. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
3. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
4. **n8n_rag_function** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
5. **Retrive Qdrant Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
6. **Embeddings OpenAI2** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
7. **RAG** (`noOp`)
   - This toolVectorStore node performs automated tasks as part of the workflow.
8. **OpenAI Chat Model2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
9. **Respond to Webhook** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
10. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
11. **Telegram** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
12. **Google Calendar** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
13. **OpenAI Chat Model3** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
14. **Structured Output Parser1** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
15. **n8n_call** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
16. **n8n_check_available** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
17. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
18. **Qdrant Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
19. **Create collection** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
20. **Refresh collection** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
21. **Get folder** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
22. **Download Files** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
23. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
24. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
25. **Token Splitter** (`noOp`)
   - This textSplitterTokenSplitter node performs automated tasks as part of the workflow.
26. **Set call fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
27. **Extract key points** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
28. **Concert start date** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
29. **Retrive Agent** (`noOp`)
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

- **创建时间**: 2025-09-29T07:07:56.343695
- **更新时间**: 2025-09-29T07:07:56.343710
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
