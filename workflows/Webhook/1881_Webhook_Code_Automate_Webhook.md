# Personal Portfolio Resume CV Chatbot

## 工作流概述

Automated workflow: Personal Portfolio Resume CV Chatbot. This workflow integrates 19 different services: stickyNote, textSplitterRecursiveCharacterTextSplitter, scheduleTrigger, documentDefaultDataLoader, stopAndError. It contains 50 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1881_Webhook_Code_Automate_Webhook.json`
- **工作流名称**: Personal Portfolio Resume CV Chatbot
- **触发方式**: 定时触发, 自动触发, 自动触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 24 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail**
- **Google Drive**
- **Google Drive Trigger**
- **No Op**
- **Noco Db**

## 工作流结构

- **功能节点**: 24 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 43 个连接

### 节点列表

#### 主要功能节点

1. **Embeddings Google Gemini** (`noOp`)
   - This embeddingsGoogleGemini node performs automated tasks as part of the workflow.
2. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
3. **Google Gemini Chat Model** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
4. **Google Drive - Resume CV File Created** (`googleDriveTrigger`)
   - This googleDriveTrigger node performs automated tasks as part of the workflow.
5. **Google Drive - Resume CV File Updated** (`googleDriveTrigger`)
   - This googleDriveTrigger node performs automated tasks as part of the workflow.
6. **Download CV File From Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
7. **Pinecone - Vector Store forr CV Content** (`noOp`)
   - This vectorStorePinecone node performs automated tasks as part of the workflow.
8. **CV File Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
9. **CV content - Recursive Character Text Splitter** (`noOp`)
   - This textSplitterRecursiveCharacterTextSplitter node performs automated tasks as part of the workflow.
10. **Chat API - webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
11. **Personal CV AI Agent Assistant** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
12. **Chat API Response - Webhook** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
13. **Chat Memory -  Window Buffer** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
14. **Resume lookup : Vector Store Tool** (`noOp`)
   - This toolVectorStore node performs automated tasks as part of the workflow.
15. **Resume Vector Store (Retrieval)** (`noOp`)
   - This vectorStorePinecone node performs automated tasks as part of the workflow.
16. **Resume Embeddings Google Gemini (retrieval)** (`noOp`)
   - This embeddingsGoogleGemini node performs automated tasks as part of the workflow.
17. **Resume Google Gemini Chat Model (retrieval)** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
18. **Save Conversation API - Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
19. **Save Conversation - NocoDB** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: create
20. **Save Conversation API Webhook - Response** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
21. **NocoDB - get all todays conversation** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: getAll
22. **Group Conversation By Unique Session + Email - Code** (`code`)
   - This code node performs automated tasks as part of the workflow.
23. **Format HTML Display  For email** (`html`)
   - This html node performs automated tasks as part of the workflow.
24. **Send Report To Gmail** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:08:01.457344
- **更新时间**: 2025-09-29T07:08:01.457805
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
