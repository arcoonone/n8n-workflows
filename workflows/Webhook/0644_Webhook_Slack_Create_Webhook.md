# Thehiveprojecttrigger Workflow

## 工作流概述

Automated workflow: Thehiveprojecttrigger Workflow. This workflow integrates 12 different services: webhook, stickyNote, httpRequest, theHiveProjectTrigger, theHiveProject. It contains 94 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0644_Webhook_Slack_Create_Webhook.json`
- **工作流名称**: Thehiveprojecttrigger Workflow
- **触发方式**: 自动触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 45 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **Slack**
- **The Hive Project**

## 工作流结构

- **功能节点**: 45 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 129 个连接

### 节点列表

#### 主要功能节点

1. **TheHive Trigger** (`theHiveProjectTrigger`)
   - This theHiveProjectTrigger node performs automated tasks as part of the workflow.
2. **Edit Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Task Modal** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **HTTP Request** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Formatting Dictionaries** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **Prep Fields For Slack** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Update Message with new Assignee** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
8. **Check if Case Options** (`if`)
   - This if node performs automated tasks as part of the workflow.
9. **Case Slack Block Rebuild** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Close Case Block Rebuild** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Severity Case Block Rebuild1** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **PAP Case Block Rebuild** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Prep Fields For PAP Slack** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Map Actions** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Build Final Block** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Prep Fields For TLP Slack** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Prep Fields For Status Slack** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Update Status in TheHive** (`theHiveProject`)
   - This theHiveProject node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: case
19. **Close Case as False Positive** (`theHiveProject`)
   - This theHiveProject node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: case
20. **Status Case Block Rebuild** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **TLP Case Block Rebuild** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **No Action Needed** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
23. **Post New Case To Slack** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
24. **Prep Fields For Slack - Close** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Prep Fields For Slack - Assign** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **Prep Fields For Slack - Severity** (`set`)
   - This set node performs automated tasks as part of the workflow.
27. **Update Case Severity** (`theHiveProject`)
   - This theHiveProject node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: case
28. **Update Case PAP** (`theHiveProject`)
   - This theHiveProject node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: case
29. **Update Case TLP** (`theHiveProject`)
   - This theHiveProject node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: case
30. **Acknowledge Close Case to Slack** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
31. **Acknowledge Severity Update to Slack** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
32. **Acknowledge PAP Update to Slack** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
33. **Acknowledge TLP Update to Slack** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
34. **Acknowledge Status Update to Slack** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
35. **Acknowledge Modal Request to Slack** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
36. **Parse Message Type** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
37. **Respond positive to Slack when someone clicks a link** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
38. **Respond 204 to Slack** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
39. **Close Modal with 204 response** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
40. **Get Slack User's Email From Slack** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
   - 资源: user
41. **Update TheHive Case with new Assignee** (`theHiveProject`)
   - This theHiveProject node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: case
42. **Respond to Slack with 200 response** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
43. **Get Email From Slack to assign the task to in TheHive** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
   - 资源: user
44. **Add a task to TheHive** (`theHiveProject`)
   - This theHiveProject node performs automated tasks as part of the workflow.
   - 资源: task
45. **Receive Button Press** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:08:00.476548
- **更新时间**: 2025-09-29T07:08:00.476565
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
