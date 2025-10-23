# Unique QRcode coupon assignment and validation for Lead Generation system

## 工作流概述

Automated workflow: Unique QRcode coupon assignment and validation for Lead Generation system. This workflow integrates 10 different services: webhook, stickyNote, httpRequest, formTrigger, set. It contains 53 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1855_Webhook_Respondtowebhook_Automation_Webhook.json`
- **工作流名称**: Unique QRcode coupon assignment and validation for Lead Generation system
- **触发方式**: Webhook触发, 自动触发, Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 21 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Email Send**
- **Google Sheets**

## 工作流结构

- **功能节点**: 21 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 94 个连接

### 节点列表

#### 主要功能节点

1. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
2. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
3. **Token SuiteCRM** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Create Lead SuiteCRM** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **On form submission** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
6. **Duplicate Lead?** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
7. **Form Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Get Coupon** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
9. **Update Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
10. **Is Duplicate?** (`if`)
   - This if node performs automated tasks as part of the workflow.
11. **Get QR** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
12. **Send Email** (`emailSend`)
   - This emailSend node performs automated tasks as part of the workflow.
13. **Update Lead** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
14. **Not used?** (`if`)
   - This if node performs automated tasks as part of the workflow.
15. **Coupon OK** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
16. **No coupon** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
17. **Coupon KO** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
18. **Token SuiteCRM 1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
19. **Set coupon** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Get Lead** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
21. **Update coupon used** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update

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

- **创建时间**: 2025-09-29T07:08:01.429814
- **更新时间**: 2025-09-29T07:08:01.429824
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
