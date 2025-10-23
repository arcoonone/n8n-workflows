# Analyze_email_headers_for_IPs_and_spoofing__3

## 工作流概述

Automated workflow: Analyze_email_headers_for_IPs_and_spoofing__3. This workflow integrates 11 different services: webhook, stickyNote, itemLists, httpRequest, code. It contains 43 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0946_Code_Webhook_Send_Webhook.json`
- **工作流名称**: Analyze_email_headers_for_IPs_and_spoofing__3
- **触发方式**: Webhook触发, Webhook触发
- **节点数量**: 27 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 27 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 36 个连接

### 节点列表

#### 主要功能节点

1. **Receive Headers** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
2. **Fraud Score** (`code`)
   - This code node performs automated tasks as part of the workflow.
3. **Respond to Webhook** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
4. **Explode Email Header** (`code`)
   - This code node performs automated tasks as part of the workflow.
5. **Split Out IPs** (`itemLists`)
   - This itemLists node performs automated tasks as part of the workflow.
6. **Extract IPs from "received"** (`code`)
   - This code node performs automated tasks as part of the workflow.
7. **IP Quality Score** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
8. **IP-API** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **Collect interesting data** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **SPF/DKIM/DMARC from "authentication-results"** (`code`)
   - This code node performs automated tasks as part of the workflow.
11. **SPF from "received-spf"** (`code`)
   - This code node performs automated tasks as part of the workflow.
12. **DKIM from "dkim-signature"** (`code`)
   - This code node performs automated tasks as part of the workflow.
13. **DMARC from "received-dmarc"** (`code`)
   - This code node performs automated tasks as part of the workflow.
14. **DKIM** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
15. **Extract Email Header from webhook** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Received Headers Present?** (`if`)
   - This if node performs automated tasks as part of the workflow.
17. **Authentication Results Present?** (`if`)
   - This if node performs automated tasks as part of the workflow.
18. **Aggregate Authentication Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **IP Data Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
20. **Merge Security Data** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
21. **Join IP Analysis into one JSON object** (`itemLists`)
   - This itemLists node performs automated tasks as part of the workflow.
   - 操作: concatenateItems
22. **Join results into one JSON object** (`itemLists`)
   - This itemLists node performs automated tasks as part of the workflow.
   - 操作: concatenateItems
23. **SPF Authentication Checker** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
24. **Set SPF Pass Status** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Set SPF Fail Status** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **Set SPF Neutral Status** (`set`)
   - This set node performs automated tasks as part of the workflow.
27. **Set SPF UnknownStatus** (`set`)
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

- **创建时间**: 2025-09-29T07:07:43.033818
- **更新时间**: 2025-09-29T07:07:43.033832
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
