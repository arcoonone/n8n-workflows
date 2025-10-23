# Zoom AI Meeting Assistant

## 工作流概述

Automated workflow: Zoom AI Meeting Assistant. This workflow integrates 19 different services: stickyNote, toolThink, emailSend, extractFromFile, splitInBatches. It contains 30 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1894_Stopanderror_Clickup_Automation_Webhook.json`
- **工作流名称**: Zoom AI Meeting Assistant
- **触发方式**: 手动触发, 自动触发
- **节点数量**: 22 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Click Up**
- **Email Send**
- **Http Request**
- **Microsoft Outlook Tool**
- **No Op**
- **Zoom**

## 工作流结构

- **功能节点**: 22 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 33 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **No Recording/Transcript available** (`stopAndError`)
   - This stopAndError node performs automated tasks as part of the workflow.
3. **Zoom: Get data of last meeting** (`zoom`)
   - This zoom node performs automated tasks as part of the workflow.
   - 操作: getAll
4. **Filter transcript URL** (`set`)
   - This set node performs automated tasks as part of the workflow.
5. **Filter: Only 1 item** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
6. **Zoom: Get transcript file** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Extract text from transcript file** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: text
8. **Format transcript text** (`set`)
   - This set node performs automated tasks as part of the workflow.
9. **Zoom: Get participants data** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Sort for mail delivery** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Format to html** (`code`)
   - This code node performs automated tasks as part of the workflow.
12. **Send meeting summary** (`emailSend`)
   - This emailSend node performs automated tasks as part of the workflow.
13. **Create tasks** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
14. **Create tasks and follow-up call** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
15. **Create follow-up call** (`microsoftOutlookTool`)
   - This microsoftOutlookTool node performs automated tasks as part of the workflow.
   - 操作: create
   - 资源: event
16. **Filter: Last 24 hours** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
17. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
18. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
19. **ClickUp** (`clickUp`)
   - This clickUp node performs automated tasks as part of the workflow.
20. **Zoom: Get transcripts data** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
21. **Anthropic Chat Model** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
22. **Think** (`noOp`)
   - This toolThink node performs automated tasks as part of the workflow.
23. **Create meeting summary** (`noOp`)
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

- **创建时间**: 2025-09-29T07:07:55.744522
- **更新时间**: 2025-09-29T07:07:55.744536
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
