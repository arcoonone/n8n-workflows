# Track Working Time and Pauses

## 工作流概述

Automated workflow: Track Working Time and Pauses. This workflow integrates 8 different services: webhook, stickyNote, switch, set, respondToWebhook. It contains 34 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1953_Respondtowebhook_Stickynote_Monitor_Webhook.json`
- **工作流名称**: Track Working Time and Pauses
- **触发方式**: Webhook触发, Webhook触发
- **节点数量**: 24 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Notion**

## 工作流结构

- **功能节点**: 24 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 18 个连接

### 节点列表

#### 主要功能节点

1. **Create new page** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 资源: databasePage
2. **Update page with end date** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
3. **If pause_in_minuten is empty** (`if`)
   - This if node performs automated tasks as part of the workflow.
4. **If page responded** (`if`)
   - This if node performs automated tasks as part of the workflow.
5. **If page exist** (`if`)
   - This if node performs automated tasks as part of the workflow.
6. **If page exist1** (`if`)
   - This if node performs automated tasks as part of the workflow.
7. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
8. **Set Break Duration** (`set`)
   - This set node performs automated tasks as part of the workflow.
9. **Update break duration for current day** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
10. **Set break duration for current day** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
11. **Get notion page by date** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
12. **Set Message - End time already tracked** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Set Message - End time tracked** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Set Message - Start time not yet tracked** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Set Message - Start not yet tracked** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Set Message - Break time tracked** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Set Message - Break time updated** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Set Message - Start time already tracked** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **Set Message - Start time already tracked1** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Get notion page with todays date** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
21. **Switch** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
22. **Get notion page with todays date1** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
23. **Respond to Webhook** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
24. **Webhook - Track Time** (`webhook`)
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

- **创建时间**: 2025-09-29T07:07:51.778526
- **更新时间**: 2025-09-29T07:07:51.778538
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
