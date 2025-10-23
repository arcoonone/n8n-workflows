# Slack Workflow

## 工作流概述

Automated workflow: Slack Workflow. This workflow integrates 13 different services: webhook, stickyNote, httpRequest, code, merge. It contains 54 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0453_Webhook_Code_Create_Webhook.json`
- **工作流名称**: Slack Workflow
- **触发方式**: Webhook触发, 自动触发
- **节点数量**: 30 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Slack**

## 工作流结构

- **功能节点**: 30 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 76 个连接

### 节点列表

#### 主要功能节点

1. **Start thread** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
2. **send help** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Validate Slack token** (`if`)
   - This if node performs automated tasks as part of the workflow.
4. **Reply to user that command was received** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **if has workflow** (`if`)
   - This if node performs automated tasks as part of the workflow.
6. **Set config** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Send debug url** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
8. **if create thread** (`if`)
   - This if node performs automated tasks as part of the workflow.
9. **Alert user that thread was created** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Add debug info** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
11. **Execute target workflow** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
12. **Add thread info** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
13. **Handle other commands** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
14. **Set thread info** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Unknown command** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Set vars** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Webhook to call for Slack command** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
18. **Reply to user directly** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
19. **Command workflow trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
20. **if has flag** (`if`)
   - This if node performs automated tasks as part of the workflow.
21. **If matches env variable** (`if`)
   - This if node performs automated tasks as part of the workflow.
22. **Found user** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **Format data into nice structure** (`code`)
   - This code node performs automated tasks as part of the workflow.
24. **REPLACE ME WITH TRIGGER** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Delete user here for example** (`postgres`)
   - This postgres node performs automated tasks as part of the workflow.
   - 操作: deleteTable
26. **Get user here for example** (`postgres`)
   - This postgres node performs automated tasks as part of the workflow.
   - 操作: select
27. **Confirm user was deleted** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
28. **Replying to thread** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
29. **parse command** (`code`)
   - This code node performs automated tasks as part of the workflow.
30. **Validate webhook signature** (`code`)
   - This code node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:08:00.202546
- **更新时间**: 2025-09-29T07:08:00.202566
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
