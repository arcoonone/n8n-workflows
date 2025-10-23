# Memorybufferwindow Workflow

## 工作流概述

Automated workflow: Memorybufferwindow Workflow. This workflow integrates 18 different services: webhook, telegramTrigger, httpRequest, stickyNote, telegram. It contains 50 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0769_Telegram_Webhook_Send_Webhook.json`
- **工作流名称**: Memorybufferwindow Workflow
- **触发方式**: 自动触发, 自动触发, Webhook触发, 定时触发
- **节点数量**: 24 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Airtable Tool**
- **Http Request**
- **No Op**
- **Telegram**
- **Telegram Trigger**

## 工作流结构

- **功能节点**: 24 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 43 个连接

### 节点列表

#### 主要功能节点

1. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
2. **Get Chart** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
3. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
4. **Telegram Trigger** (`telegramTrigger`)
   - This telegramTrigger node performs automated tasks as part of the workflow.
5. **Send Analysis** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
6. **Workflow Input Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
7. **response** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Download Chart** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **Get Chart URL** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Send Chart** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
   - 操作: sendPhoto
11. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
12. **Switch** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
13. **Transcribe** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 操作: transcribe
   - 资源: audio
14. **Download File** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
   - 资源: file
15. **Set Text** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Set Values** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Technical Analysis** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 操作: analyze
   - 资源: image
18. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
19. **Set Text1** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Save Ticker** (`airtableTool`)
   - This airtableTool node performs automated tasks as part of the workflow.
   - 操作: create
21. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
22. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
23. **Run Agent** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
24. **Get tokens** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search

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

- **创建时间**: 2025-09-29T07:07:56.342809
- **更新时间**: 2025-09-29T07:07:56.342822
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
