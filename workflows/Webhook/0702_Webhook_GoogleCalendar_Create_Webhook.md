# Stickynote Workflow

## 工作流概述

Automated workflow: Stickynote Workflow. This workflow integrates 10 different services: webhook, stickyNote, httpRequest, airtable, respondToWebhook. It contains 62 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0702_Webhook_GoogleCalendar_Create_Webhook.json`
- **工作流名称**: Stickynote Workflow
- **触发方式**: Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 22 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Google Calendar**
- **Google Sheets**
- **Http Request**

## 工作流结构

- **功能节点**: 22 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 120 个连接

### 节点列表

#### 主要功能节点

1. **Check if user found** (`if`)
   - This if node performs automated tasks as part of the workflow.
2. **Check if available** (`if`)
   - This if node performs automated tasks as part of the workflow.
3. **Check for malformed date** (`if`)
   - This if node performs automated tasks as part of the workflow.
4. **Create Ticket** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Create Customer in DB** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Check if submitted succesfully** (`if`)
   - This if node performs automated tasks as part of the workflow.
7. **Ticket Created Successfully** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
8. **Airtable Endpoint** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
9. **Gcal Endpoint** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
10. **Zendesk Endpoint** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
11. **Voiceflow Endpoint** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
12. **Extract Phone Number** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Extract Zendesk Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Extract Gcal Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Extract Airtable Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Create Airtable Data** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: create
17. **Query Google Sheets for Phone** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
18. **Respond to Webhook with Customer Data** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
19. **Check Calendar Availability** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
   - 资源: calendar
20. **Create Calendar Event** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
21. **Set Calendar Success Message** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Respond with Success** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:08:00.713260
- **更新时间**: 2025-09-29T07:08:00.713272
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
