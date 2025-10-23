# New Ticket Alerts to Teams

## 工作流概述

Automated workflow: New Ticket Alerts to Teams. This workflow processes data and performs automated tasks.

## 基本信息

- **文件名**: `1933_Redis_Code_Create_Webhook.json`
- **工作流名称**: New Ticket Alerts to Teams
- **触发方式**: 定时触发
- **节点数量**: 8 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **Microsoft Teams**
- **Redis**

## 工作流结构

- **功能节点**: 8 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 9 个连接

### 节点列表

#### 主要功能节点

1. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
2. **Add Filterable Parameter** (`code`)
   - This code node performs automated tasks as part of the workflow.
3. **Query Database** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: get
4. **Filter Out Tickets that have already been sent** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
5. **Get New Tickets** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Combine like Companies** (`code`)
   - This code node performs automated tasks as part of the workflow.
7. **Teams to Dispatch** (`microsoftTeams`)
   - This microsoftTeams node performs automated tasks as part of the workflow.
   - 资源: chatMessage
8. **Log in Redis** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set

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

- **创建时间**: 2025-09-29T07:07:51.557261
- **更新时间**: 2025-09-29T07:07:51.557275
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
