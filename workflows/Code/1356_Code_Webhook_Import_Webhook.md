# Bitrix24 Task Form Widget Application Workflow example with Webhook Integration

## 工作流概述

Automated workflow: Bitrix24 Task Form Widget Application Workflow example with Webhook Integration. This workflow processes data and performs automated tasks.

## 基本信息

- **文件名**: `1356_Code_Webhook_Import_Webhook.json`
- **工作流名称**: Bitrix24 Task Form Widget Application Workflow example with Webhook Integration
- **触发方式**: Webhook触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 20 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 20 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 67 个连接

### 节点列表

#### 主要功能节点

1. **Bitrix24 Handler** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
2. **Extract Credentials** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Check Event Type** (`code`)
   - This code node performs automated tasks as part of the workflow.
4. **Is Installation?** (`if`)
   - This if node performs automated tasks as part of the workflow.
5. **Register Placement** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Process Settings** (`function`)
   - This function node performs automated tasks as part of the workflow.
7. **Installation Response** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
8. **Has Valid Settings?** (`if`)
   - This if node performs automated tasks as part of the workflow.
9. **Get Task Data** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Format Task Data** (`function`)
   - This function node performs automated tasks as part of the workflow.
11. **Task View Response** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
12. **Save Installation Settings** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write
13. **Set Settings Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Create Settings File** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toJson
15. **Read Installation Settings** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
16. **If Installation finished** (`if`)
   - This if node performs automated tasks as part of the workflow.
17. **Installation finished Response** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
18. **Merge Installation info** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
19. **Extract Installation Settings** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: fromJson
20. **Merge request data with installation settings** (`merge`)
   - This merge node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:43.239054
- **更新时间**: 2025-09-29T07:07:43.239135
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
