# WooCommerce AI Chatbot Workflow for Post-Sales Support

## 工作流概述

Automated workflow: WooCommerce AI Chatbot Workflow for Post-Sales Support. This workflow integrates 20 different services: stickyNote, vectorStoreQdrant, lmChatOpenAi, chatTrigger, telegramTool. It contains 44 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1575_Telegramtool_Woocommercetool_Automate_Webhook.json`
- **工作流名称**: WooCommerce AI Chatbot Workflow for Post-Sales Support
- **触发方式**: 手动触发, 自动触发
- **节点数量**: 26 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Drive**
- **Http Request**
- **No Op**
- **Telegram Tool**
- **Woo Commerce Tool**

## 工作流结构

- **功能节点**: 26 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 34 个连接

### 节点列表

#### 主要功能节点

1. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
2. **Simple Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
3. **get_order** (`wooCommerceTool`)
   - This wooCommerceTool node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: order
4. **get_orders** (`wooCommerceTool`)
   - This wooCommerceTool node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: order
5. **get_user** (`wooCommerceTool`)
   - This wooCommerceTool node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: customer
6. **Calculator** (`noOp`)
   - This toolCalculator node performs automated tasks as part of the workflow.
7. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
8. **Create collection** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **Refresh collection** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Get folder** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 资源: fileFolder
11. **Download Files** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
12. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
13. **Token Splitter** (`noOp`)
   - This textSplitterTokenSplitter node performs automated tasks as part of the workflow.
14. **Qdrant Vector Store1** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
15. **Embeddings OpenAI1** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
16. **Qdrant Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
17. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
18. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
19. **ToS** (`noOp`)
   - This toolVectorStore node performs automated tasks as part of the workflow.
20. **get_tracking** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
21. **When Executed by Another Workflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
22. **Post-Sales Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
23. **human_assistence** (`telegramTool`)
   - This telegramTool node performs automated tasks as part of the workflow.
24. **Get tracking** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
25. **Set tracking code** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **GPT 4o-mini** (`noOp`)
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

- **创建时间**: 2025-09-29T07:07:58.039878
- **更新时间**: 2025-09-29T07:07:58.039947
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
