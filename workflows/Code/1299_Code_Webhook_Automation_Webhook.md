# Slack Workflow

## 工作流概述

Automated workflow: Slack Workflow. This workflow integrates 23 different services: stickyNote, textSplitterRecursiveCharacterTextSplitter, chainRetrievalQa, lmChatOpenAi, if. It contains 52 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1299_Code_Webhook_Automation_Webhook.json`
- **工作流名称**: Slack Workflow
- **触发方式**: 自动触发, Webhook触发
- **节点数量**: 26 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 26 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 41 个连接

### 节点列表

#### 主要功能节点

1. **Send message** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
2. **Execute JavaScript** (`code`)
   - This code node performs automated tasks as part of the workflow.
3. **Recursive Character Text Splitter** (`noOp`)
   - This textSplitterRecursiveCharacterTextSplitter node performs automated tasks as part of the workflow.
4. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
5. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
6. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
7. **Embeddings OpenAI2** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
8. **Vector Store Retriever** (`noOp`)
   - This retrieverVectorStore node performs automated tasks as part of the workflow.
9. **Download PDF** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **PDFs to download** (`noOp`)
   - BTC Whitepaper + metadata
11. **Read Pinecone Vector Store** (`noOp`)
   - This vectorStorePinecone node performs automated tasks as part of the workflow.
12. **Question and Answer Chain** (`noOp`)
   - This chainRetrievalQa node performs automated tasks as part of the workflow.
13. **Anthropic Chat Model** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
14. **Get calendar availability** (`noOp`)
   - This toolHttpRequest node performs automated tasks as part of the workflow.
15. **Appointment booking agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
16. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
17. **Insert into Pinecone vector store** (`noOp`)
   - This vectorStorePinecone node performs automated tasks as part of the workflow.
18. **Book appointment** (`noOp`)
   - This toolHttpRequest node performs automated tasks as part of the workflow.
19. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
20. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
21. **Add automation label** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: addLabels
22. **On new email to nathan's inbox** (`gmailTrigger`)
   - This gmailTrigger node performs automated tasks as part of the workflow.
23. **Add music label** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: addLabels
24. **Assign label with AI** (`noOp`)
   - This textClassifier node performs automated tasks as part of the workflow.
25. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
26. **Whether email contains n8n** (`if`)
   - This if node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:43.149224
- **更新时间**: 2025-09-29T07:07:43.149283
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
