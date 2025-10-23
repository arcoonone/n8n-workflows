# 🤖 AI Powered RAG Chatbot for Your Docs + Google Drive + Gemini + Qdrant

## 工作流概述

Automated workflow: 🤖 AI Powered RAG Chatbot for Your Docs + Google Drive + Gemini + Qdrant. This workflow integrates 25 different services: stickyNote, vectorStoreQdrant, merge, lmChatOpenAi, if. It contains 66 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1185_Telegram_Wait_Automate_Webhook.json`
- **工作流名称**: 🤖 AI Powered RAG Chatbot for Your Docs + Google Drive + Gemini + Qdrant
- **触发方式**: 手动触发, Webhook触发
- **节点数量**: 35 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Docs**
- **Google Drive**
- **No Op**
- **Telegram**

## 工作流结构

- **功能节点**: 35 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 23 个连接

### 节点列表

#### 主要功能节点

1. **Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
2. **Token Splitter** (`noOp`)
   - This textSplitterTokenSplitter node performs automated tasks as part of the workflow.
3. **Qdrant Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
4. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
5. **Wait** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
6. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
7. **Google Gemini Chat Model** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
8. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
9. **Extract Meta Data** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
10. **Get File Contents** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: text
11. **Download File From Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
12. **Find File Ids in Google Drive Folder** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
13. **text-embeddings-3-large** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
14. **Google Folder ID** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **gpt-4o-mini1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
16. **Delete Qdrant Points by File ID** (`noOp`)
   - This code node performs automated tasks as part of the workflow.
17. **Qdrant Collection Name** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **File Id List** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
19. **Merge1** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
20. **Merge2** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
21. **Confirm Qdrant Delete Points** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
   - 操作: sendAndWait
22. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
23. **Send Declined Message** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
24. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
25. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
26. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
27. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
28. **Google Gemini Chat Model1** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
29. **text-embeddings-3-large1** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
30. **Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: createFromText
31. **Respond to User** (`set`)
   - This set node performs automated tasks as part of the workflow.
32. **Update Chat History** (`googleDocs`)
   - This googleDocs node performs automated tasks as part of the workflow.
   - 操作: update
33. **Qdrant Vector Store Tool** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
34. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
35. **Send Completed Message** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:56.746656
- **更新时间**: 2025-09-29T07:07:56.746667
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
