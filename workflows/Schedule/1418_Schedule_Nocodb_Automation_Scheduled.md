# Noco Kanban Board with AI Prioritization

## 工作流概述

Automated workflow: Noco Kanban Board with AI Prioritization. This workflow integrates 15 different services: stickyNote, formTrigger, scheduleTrigger, agent, outputParserStructured. It contains 33 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1418_Schedule_Nocodb_Automation_Scheduled.json`
- **工作流名称**: Noco Kanban Board with AI Prioritization
- **触发方式**: 自动触发, 手动触发, 定时触发
- **节点数量**: 22 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Email Send**
- **No Op**
- **Noco Db**
- **Slack**

## 工作流结构

- **功能节点**: 22 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 34 个连接

### 节点列表

#### 主要功能节点

1. **Incident Form** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
2. **Assign Category** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
3. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
4. **Structure Output Todoist Ready1** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
5. **Get incident definitions** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: getAll
6. **Insert Incident** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: create
7. **Aggregate for AI parsing** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
8. **On schedule or during flow** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
9. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
10. **Task is not picked up after expected response** (`if`)
   - This if node performs automated tasks as part of the workflow.
11. **Send email to client** (`emailSend`)
   - This emailSend node performs automated tasks as part of the workflow.
12. **Check status every day** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
13. **Send email to asignee** (`emailSend`)
   - This emailSend node performs automated tasks as part of the workflow.
14. **Get Unpicked Tasks** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: getAll
15. **Get Unfinished Tasks** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: getAll
16. **Task is not complete in expected time** (`if`)
   - This if node performs automated tasks as part of the workflow.
17. **Send email to client1** (`emailSend`)
   - This emailSend node performs automated tasks as part of the workflow.
18. **If there is asignee email** (`if`)
   - This if node performs automated tasks as part of the workflow.
19. **If there is assignee slack** (`if`)
   - This if node performs automated tasks as part of the workflow.
20. **Slack to assignee** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
21. **Send another email to asignee** (`emailSend`)
   - This emailSend node performs automated tasks as part of the workflow.
22. **Format for Noco** (`set`)
   - This set node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:52.087496
- **更新时间**: 2025-09-29T07:07:52.087523
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
