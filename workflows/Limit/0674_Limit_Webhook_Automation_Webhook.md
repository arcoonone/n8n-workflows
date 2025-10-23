# Gmailtrigger Workflow

## 工作流概述

Automated workflow: Gmailtrigger Workflow. This workflow integrates 13 different services: webhook, stickyNote, httpRequest, code, gmailTrigger. It contains 48 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0674_Limit_Webhook_Automation_Webhook.json`
- **工作流名称**: Gmailtrigger Workflow
- **触发方式**: 自动触发, Webhook触发, Webhook触发
- **节点数量**: 33 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail Trigger**

## 工作流结构

- **功能节点**: 33 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 36 个连接

### 节点列表

#### 主要功能节点

1. **Gmail Trigger** (`gmailTrigger`)
   - This gmailTrigger node performs automated tasks as part of the workflow.
2. **Gmail - Extract Received Headers** (`code`)
   - This code node performs automated tasks as part of the workflow.
3. **Gmail - Extract Original From IP** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Gmail - Original IP Found?** (`if`)
   - This if node performs automated tasks as part of the workflow.
5. **Gmail - Query IP Quality Score API** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Gmail - Query IP API** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Gmail - Authentication-Results Header?** (`if`)
   - This if node performs automated tasks as part of the workflow.
8. **Gmail - Received-SPF Header?** (`if`)
   - This if node performs automated tasks as part of the workflow.
9. **Gmail - Extract Authentication-Results Header** (`code`)
   - This code node performs automated tasks as part of the workflow.
10. **Gmail - Extract Received-SPF Header** (`code`)
   - This code node performs automated tasks as part of the workflow.
11. **Gmail - Determine Auth Values** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **Gmail - Set SPF Value** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Gmail - No SPF Found** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Gmail - Format Output** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Gmail - DKIM Signature Found** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Gmail - DKIM-Signature Header?** (`if`)
   - This if node performs automated tasks as part of the workflow.
17. **Gmail - No DKIM Signature Found** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Gmail - Set DMARC Value** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **Gmail - Extract DMARC Header** (`code`)
   - This code node performs automated tasks as part of the workflow.
20. **Gmail - DMARC Header?** (`if`)
   - This if node performs automated tasks as part of the workflow.
21. **Gmail - No DMARC Header** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Set Gmail Headers Here** (`set`)
   - This set node performs automated tasks as part of the workflow.
23. **Format Individual Auth Outputs1** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **Format Combined Auth Output1** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Gmail - Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
26. **Gmail - Remove Extra Received Headers** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
27. **Gmail - Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
28. **Gmail - Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
29. **Gmail - Set Headers** (`set`)
   - This set node performs automated tasks as part of the workflow.
30. **Gmail - Respond to Webhook** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
31. **Aggregate Received-SPF Headers1** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
32. **Set Gmail Webhook Headers Here** (`set`)
   - This set node performs automated tasks as part of the workflow.
33. **Skip IP Check** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:47.430112
- **更新时间**: 2025-09-29T07:07:47.430119
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
