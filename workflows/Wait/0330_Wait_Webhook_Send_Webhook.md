# Httprequest Workflow

## 工作流概述

Automated workflow: Httprequest Workflow. This workflow integrates 14 different services: webhook, itemLists, httpRequest, filter, wait. It contains 42 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0330_Wait_Webhook_Send_Webhook.json`
- **工作流名称**: Httprequest Workflow
- **触发方式**: Webhook触发, 自动触发
- **节点数量**: 23 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 23 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 55 个连接

### 节点列表

#### 主要功能节点

1. **VirusTotal result** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
2. **DNS Lookup** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Set IP From Lookup** (`code`)
   - This code node performs automated tasks as part of the workflow.
4. **Set IP** (`set`)
   - This set node performs automated tasks as part of the workflow.
5. **Merge VirusTotal & Greynoise results** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
6. **Is IP?** (`if`)
   - This if node performs automated tasks as part of the workflow.
7. **Start VirusTotal Scan** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
8. **VirusTotal Summary** (`set`)
   - This set node performs automated tasks as part of the workflow.
9. **VirusTotal ready?** (`if`)
   - This if node performs automated tasks as part of the workflow.
10. **Wait 5s** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
11. **Webhook** (`webhook`)
   - Example:

curl -X POST "{{ $env.WEBHOOK_URL }}" \
                 -H "Content-Type: application/json" \
                 -d '{"data": [{"url": "1.1.1.1"}, {"url": "88.204.59.2"}, {"url": "54.36.148.188"}, {"url": "facebook.com"}], "email": "user@domain.com"}'
12. **Get List of URLs** (`itemLists`)
   - This itemLists node performs automated tasks as part of the workflow.
13. **Set Email** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Merge Greynoise results** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
15. **Send Report Slack** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
16. **Send Report Email** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
17. **Greynoise Summary** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
19. **Combine looped items** (`code`)
   - This code node performs automated tasks as part of the workflow.
20. **Filter** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
21. **GreyNoise RIOT lookup** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
22. **GreyNoise IP Check** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **Form Trigger** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:58.409846
- **更新时间**: 2025-09-29T07:07:58.409863
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
