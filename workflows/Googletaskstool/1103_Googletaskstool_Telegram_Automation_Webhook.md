# agente

## 工作流概述

Automated workflow: agente. This workflow integrates 19 different services: convertToFile, stickyNote, scheduleTrigger, switch, lmChatOpenAi. It contains 56 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1103_Googletaskstool_Telegram_Automation_Webhook.json`
- **工作流名称**: agente
- **触发方式**: 自动触发, 定时触发, Webhook触发
- **节点数量**: 31 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Tasks Tool**
- **N8N Nodes Evolution Api.Evolution Api**
- **No Op**
- **Telegram**
- **Telegram Tool**
- **Telegram Trigger**

## 工作流结构

- **功能节点**: 31 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 46 个连接

### 节点列表

#### 主要功能节点

1. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
2. **Assistente clinica interno** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
3. **Google Tasks** (`googleTasksTool`)
   - This googleTasksTool node performs automated tasks as part of the workflow.
4. **MCP Google Calendar** (`noOp`)
   - This mcpClientTool node performs automated tasks as part of the workflow.
5. **Receber Mensagem Telegram** (`telegramTrigger`)
   - This telegramTrigger node performs automated tasks as part of the workflow.
6. **Postgres Chat Memory** (`noOp`)
   - This memoryPostgresChat node performs automated tasks as part of the workflow.
7. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
8. **Assistente Clínica** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
9. **Enviar alerta de cancelamento** (`telegramTool`)
   - This telegramTool node performs automated tasks as part of the workflow.
10. **Gatilho diário** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
11. **Assistente de confirmação** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
12. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
13. **Postgres Chat Memory1** (`noOp`)
   - This memoryPostgresChat node performs automated tasks as part of the workflow.
14. **MCP Google Calendar2** (`noOp`)
   - This mcpClientTool node performs automated tasks as part of the workflow.
15. **MCP GMAIL** (`noOp`)
   - This mcpClientTool node performs automated tasks as part of the workflow.
16. **MCP CALENDAR** (`noOp`)
   - This mcpClientTool node performs automated tasks as part of the workflow.
17. **Telegram** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
18. **OpenRouter Chat Model1** (`noOp`)
   - This lmChatOpenRouter node performs automated tasks as part of the workflow.
19. **Webhook1** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
20. **Edit Fields1** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **Switch** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
22. **OpenAI** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 操作: transcribe
   - 资源: audio
23. **Evolution API** (`n8n-nodes-evolution-api.evolutionApi`)
   - This evolutionApi node performs automated tasks as part of the workflow.
   - 操作: get-media-base64
   - 资源: chat-api
24. **Convert to File** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toBinary
25. **OpenAI1** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 操作: analyze
   - 资源: image
26. **AI Agent2** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
27. **OpenRouter Chat Model2** (`noOp`)
   - This lmChatOpenRouter node performs automated tasks as part of the workflow.
28. **Evolution API2** (`n8n-nodes-evolution-api.evolutionApi`)
   - This evolutionApi node performs automated tasks as part of the workflow.
   - 资源: messages-api
29. **CallToHuman** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
30. **OpenAI Chat Model2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
31. **REMINDER** (`n8n-nodes-evolution-api.evolutionApi`)
   - This evolutionApi node performs automated tasks as part of the workflow.
   - 资源: messages-api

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

- **创建时间**: 2025-09-29T07:07:45.575829
- **更新时间**: 2025-09-29T07:07:45.575841
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
