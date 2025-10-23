# My workflow 2

## 工作流概述

Automated workflow: My workflow 2. This workflow integrates 9 different services: stickyNote, httpRequest, code, scheduleTrigger, splitOut. It contains 44 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0774_Splitout_Code_Automate_Webhook.json`
- **工作流名称**: My workflow 2
- **触发方式**: 定时触发
- **节点数量**: 21 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 21 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 72 个连接

### 节点列表

#### 主要功能节点

1. **Token Request** (`httpRequest`)
   - Get the token from Dartagnan that expires after 60 minutes
2. **Assign Credentials** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Dartagnan Project list** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Create email template** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **List Available Email Template Braze** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Filtered Project Campaign** (`httpRequest`)
   - POC Avec la derniere valeur avant iteration sur une boucle for dans la v2
7. **Filtering Dartagnan Campaigns** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
9. **Filtering Braze Email Template** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Not existing In Braze** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
11. **Existing In Braze** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
12. **Dartagnan HTML & MEDIA To Update** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **Encode Content To Update** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Dartagnan HTML & MEDIA Campagne to Create** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Encode Content to Create** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **If campaign is modified recently** (`if`)
   - This if node performs automated tasks as part of the workflow.
17. **Filter Braze vs Dartagnan** (`if`)
   - This if node performs automated tasks as part of the workflow.
18. **Embed image in HTML** (`code`)
   - This code node performs automated tasks as part of the workflow.
19. **Embed image in HTML 1** (`code`)
   - This code node performs automated tasks as part of the workflow.
20. **Every 5 minutes start** (`scheduleTrigger`)
   - This node is a scheduled trigger that will synchronize ever
21. **Update existing email template in Braze** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.169047
- **更新时间**: 2025-09-29T07:07:53.169069
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
