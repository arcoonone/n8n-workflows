# Webhook Workflow

## 工作流概述

Automated workflow: Webhook Workflow. This workflow integrates 18 different services: webhook, stickyNote, httpRequest, filter, markdown. It contains 42 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0920_HubSpot_Splitout_Create_Webhook.json`
- **工作流名称**: Webhook Workflow
- **触发方式**: Webhook触发, 自动触发, 自动触发
- **节点数量**: 25 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail**
- **Google Calendar Tool**
- **Http Request**
- **Hubspot**
- **Hubspot Trigger**
- **No Op**

## 工作流结构

- **功能节点**: 25 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 25 个连接

### 节点列表

#### 主要功能节点

1. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
2. **Try Again** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Success** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Calendar Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
5. **Create Event with Attendee** (`googleCalendarTool`)
   - This googleCalendarTool node performs automated tasks as part of the workflow.
6. **Create Event** (`googleCalendarTool`)
   - This googleCalendarTool node performs automated tasks as part of the workflow.
7. **Get Events** (`googleCalendarTool`)
   - This googleCalendarTool node performs automated tasks as part of the workflow.
   - 操作: getAll
8. **Delete Event** (`googleCalendarTool`)
   - This googleCalendarTool node performs automated tasks as part of the workflow.
   - 操作: delete
9. **Update Event** (`googleCalendarTool`)
   - This googleCalendarTool node performs automated tasks as part of the workflow.
   - 操作: update
10. **When Executed by Another Workflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
11. **OpenAI Chat Model2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
12. **calendarAgent** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
13. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
14. **Get list of owners** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Split Out owners** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
16. **Get current owner** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
17. **HubSpot Trigger** (`hubspotTrigger`)
   - This hubspotTrigger node performs automated tasks as part of the workflow.
18. **Enter your company data here** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **If a contact is created** (`if`)
   - This if node performs automated tasks as part of the workflow.
20. **Get all info about the contact** (`hubspot`)
   - This hubspot node performs automated tasks as part of the workflow.
   - 操作: get
21. **Write a personalized message** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
22. **Send the message** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
23. **Set owner to contact** (`hubspot`)
   - This hubspot node performs automated tasks as part of the workflow.
24. **Transforms markdown to HTML** (`markdown`)
   - This markdown node performs automated tasks as part of the workflow.
25. **OpenAI Model** (`noOp`)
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

- **创建时间**: 2025-09-29T07:07:47.213119
- **更新时间**: 2025-09-29T07:07:47.213135
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
