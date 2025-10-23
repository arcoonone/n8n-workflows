# OpenAI Personal Shopper with RAG and WooCommerce

## 工作流概述

Automated workflow: OpenAI Personal Shopper with RAG and WooCommerce. This workflow integrates 18 different services: stickyNote, httpRequest, textSplitterTokenSplitter, vectorStoreQdrant, agent. It contains 34 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1857_Woocommercetool_Manual_Automation_Webhook.json`
- **工作流名称**: OpenAI Personal Shopper with RAG and WooCommerce
- **触发方式**: 手动触发
- **节点数量**: 21 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Drive**
- **Http Request**
- **No Op**
- **Woo Commerce Tool**

## 工作流结构

- **功能节点**: 21 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 16 个连接

### 节点列表

#### 主要功能节点

1. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
2. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
3. **Calculator** (`noOp`)
   - This toolCalculator node performs automated tasks as part of the workflow.
4. **Edit Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
5. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
6. **RAG** (`noOp`)
   - This toolVectorStore node performs automated tasks as part of the workflow.
7. **Qdrant Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
8. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
9. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
10. **personal_shopper** (`wooCommerceTool`)
   - This wooCommerceTool node performs automated tasks as part of the workflow.
   - 操作: getAll
11. **Information Extractor** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
12. **OpenAI Chat Model2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
13. **Google Drive2** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
14. **Google Drive1** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
15. **Embeddings OpenAI3** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
16. **Default Data Loader2** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
17. **Token Splitter1** (`noOp`)
   - This textSplitterTokenSplitter node performs automated tasks as part of the workflow.
18. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
19. **HTTP Request** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
20. **Qdrant Vector Store1** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
21. **AI Agent** (`noOp`)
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

- **创建时间**: 2025-09-29T07:08:01.627015
- **更新时间**: 2025-09-29T07:08:01.627030
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
