# Email AI Auto-responder. Summerize and send email

## 工作流概述

Automated workflow: Email AI Auto-responder. Summerize and send email. This workflow integrates 18 different services: textClassifier, stickyNote, markdown, httpRequest, textSplitterTokenSplitter. It contains 40 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1277_Emailreadimap_Manual_Send_Webhook.json`
- **工作流名称**: Email AI Auto-responder. Summerize and send email
- **触发方式**: 手动触发
- **节点数量**: 23 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Email Read Imap**
- **Email Send**
- **Google Drive**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 23 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 42 个连接

### 节点列表

#### 主要功能节点

1. **Email Trigger (IMAP)** (`emailReadImap`)
   - This emailReadImap node performs automated tasks as part of the workflow.
2. **Markdown** (`markdown`)
   - This markdown node performs automated tasks as part of the workflow.
3. **DeepSeek R1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
4. **Send Email** (`emailSend`)
   - This emailSend node performs automated tasks as part of the workflow.
5. **Qdrant Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
6. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
7. **Email Classifier** (`noOp`)
   - This textClassifier node performs automated tasks as part of the workflow.
8. **Email Summarization Chain** (`noOp`)
   - This chainSummarization node performs automated tasks as part of the workflow.
9. **Write email** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
10. **Review email** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
11. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
12. **Create collection** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **Refresh collection** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
14. **Get folder** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
15. **Download Files** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
16. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
17. **Token Splitter** (`noOp`)
   - This textSplitterTokenSplitter node performs automated tasks as part of the workflow.
18. **Qdrant Vector Store1** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
19. **Embeddings OpenAI1** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
20. **Do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
21. **OpenAI** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
22. **DeepSeek** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
23. **OpenAI 4-o-mini** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:44.352487
- **更新时间**: 2025-09-29T07:07:44.352505
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
