# Standup Bot - Worker

## 工作流概述

Production-ready workflow: Standup Bot - Worker. This workflow has been optimized for production use with comprehensive error handling, security, and documentation.

## 基本信息

- **文件名**: `0066_Webhook_Cron_Automate_Scheduled.json`
- **工作流名称**: Standup Bot - Worker
- **触发方式**: Webhook触发, Webhook触发, 定时触发
- **节点数量**: 29 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Mattermost**

## 工作流结构

- **功能节点**: 29 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 0 个连接

### 节点列表

#### 主要功能节点

1. **publish report** (`mattermost`)
2. **get user data** (`httpRequest`)
3. **open-standup-dialog?** (`if`)
4. **Action from MM** (`webhook`)
5. **Slash Cmd from MM** (`webhook`)
6. **config?** (`if`)
7. **open config dialog** (`httpRequest`)
8. **Prep Config Dialog** (`function`)
9. **callback ID?** (`switch`)
10. **standup-config** (`noOp`)
11. **standup-answers** (`noOp`)
12. **Prep Config Override** (`function`)
13. **Override Config** (`executeWorkflow`)
14. **Read Config 1** (`executeWorkflow`)
15. **Read Config 2** (`executeWorkflow`)
16. **confirm success** (`mattermost`)
   - 操作: postEphemeral
17. **Read Config 3** (`executeWorkflow`)
18. **Filter Due Standups** (`function`)
19. **Prep Request Standup** (`function`)
20. **Create Channel** (`httpRequest`)
21. **Remind Users** (`httpRequest`)
22. **Get User** (`httpRequest`)
23. **Prep Reminder** (`function`)
24. **Prep Standup Dialog** (`function`)
25. **open standup dialog** (`httpRequest`)
26. **Prep Report** (`function`)
27. **Delete ReminderPost** (`mattermost`)
   - 操作: delete
28. **Update Post** (`httpRequest`)
29. **Every hour** (`cron`)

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

- **创建时间**: 2025-09-29T07:08:00.078287
- **更新时间**: 2025-09-29T07:08:00.078335
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
