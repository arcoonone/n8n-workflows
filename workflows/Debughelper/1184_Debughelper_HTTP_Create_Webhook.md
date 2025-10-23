# Build your first AI MCP Server

## 工作流概述

Automated workflow: Build your first AI MCP Server. This workflow integrates 15 different services: stickyNote, httpRequest, agent, mcpClientTool, switch. It contains 39 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1184_Debughelper_HTTP_Create_Webhook.json`
- **工作流名称**: Build your first AI MCP Server
- **触发方式**: 自动触发
- **节点数量**: 22 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Calendar Tool**
- **No Op**

## 工作流结构

- **功能节点**: 22 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 14 个连接

### 节点列表

#### 主要功能节点

1. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
2. **SearchEvent** (`googleCalendarTool`)
   - This googleCalendarTool node performs automated tasks as part of the workflow.
   - 操作: getAll
3. **CreateEvent** (`googleCalendarTool`)
   - This googleCalendarTool node performs automated tasks as part of the workflow.
4. **UpdateEvent** (`googleCalendarTool`)
   - This googleCalendarTool node performs automated tasks as part of the workflow.
   - 操作: update
5. **DeleteEvent** (`googleCalendarTool`)
   - This googleCalendarTool node performs automated tasks as part of the workflow.
   - 操作: delete
6. **Google Calendar MCP** (`noOp`)
   - This mcpTrigger node performs automated tasks as part of the workflow.
7. **When Executed by Another Workflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
8. **Switch** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
9. **Convert Text to Upper Case** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Convert Text to Lower Case** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Convert Text** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
12. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
13. **Simple Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
14. **Calendar MCP** (`noOp`)
   - This mcpClientTool node performs automated tasks as part of the workflow.
15. **My Functions** (`noOp`)
   - This mcpClientTool node performs automated tasks as part of the workflow.
16. **My Functions Server** (`noOp`)
   - This mcpTrigger node performs automated tasks as part of the workflow.
17. **Random user data** (`debugHelper`)
   - This debugHelper node performs automated tasks as part of the workflow.
18. **Generate random user data** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
19. **Return only some fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Joke Request** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
21. **Random Jokes** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
22. **OpenAI 4o** (`noOp`)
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

- **创建时间**: 2025-09-29T07:07:44.226760
- **更新时间**: 2025-09-29T07:07:44.226768
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
