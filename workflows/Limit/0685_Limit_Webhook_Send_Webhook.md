# Set Workflow

## 工作流概述

Automated workflow: Set Workflow. This workflow integrates 14 different services: webhook, stickyNote, httpRequest, switch, respondToWebhook. It contains 43 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0685_Limit_Webhook_Send_Webhook.json`
- **工作流名称**: Set Workflow
- **触发方式**: Webhook触发, Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 21 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **Service Now**
- **Slack**

## 工作流结构

- **功能节点**: 21 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 49 个连接

### 节点列表

#### 主要功能节点

1. **Parse Webhook** (`set`)
   - This set node performs automated tasks as part of the workflow.
2. **Close Modal Popup** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
3. **Route Message** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
4. **ServiceNow Modal** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
6. **Send 200** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
7. **ServiceNow** (`serviceNow`)
   - This serviceNow node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: incident
8. **Channel - Notify User no Incidents Matched** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
9. **DM - Notify User no Incidents Matched** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
10. **Were Incidents Found?** (`if`)
   - This if node performs automated tasks as part of the workflow.
11. **No Matches - Was a Channel Selected?** (`if`)
   - This if node performs automated tasks as part of the workflow.
12. **Sort by Most Recent** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
13. **Retain First 5 Incidents** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
14. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
15. **Format Incident Details** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Format Slack Message** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Concatenate Incident Details** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
18. **DM - Send Matching Incidents** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
19. **Channel - Send Matching Incidents** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
20. **Was a Channel Selected?** (`if`)
   - This if node performs automated tasks as part of the workflow.
21. **Respond to Slack Webhook** (`respondToWebhook`)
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

- **创建时间**: 2025-09-29T07:07:47.506752
- **更新时间**: 2025-09-29T07:07:47.506770
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
