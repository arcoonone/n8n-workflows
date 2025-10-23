# Airtable Workflow

## 工作流概述

Automated workflow: Airtable Workflow. This workflow integrates 10 different services: filter, formTrigger, httpRequest, stickyNote, airtable. It contains 44 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0654_Splitout_Code_Create_Webhook.json`
- **工作流名称**: Airtable Workflow
- **触发方式**: 自动触发, 自动触发
- **节点数量**: 26 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Http Request**

## 工作流结构

- **功能节点**: 26 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 45 个连接

### 节点列表

#### 主要功能节点

1. **Get Base Schema** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: getSchema
   - 资源: base
2. **On form submission** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
3. **Filter Unsupported FieldTypes** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
4. **Combine Fields** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
5. **Render Form** (`form`)
   - This form node performs automated tasks as part of the workflow.
6. **Files To List** (`code`)
   - This code node performs automated tasks as part of the workflow.
7. **Fields to List** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
8. **Covert to n8n Form Fields** (`code`)
   - This code node performs automated tasks as part of the workflow.
9. **Filter Table** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
10. **Baserow List Fields** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Covert to n8n Form Fields1** (`code`)
   - This code node performs automated tasks as part of the workflow.
12. **Combine Fields1** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
13. **Filter Unsupported FieldTypes1** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
14. **Render Form1** (`form`)
   - This form node performs automated tasks as part of the workflow.
15. **Baserow Create Row** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **On form submission1** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
17. **Files To List1** (`code`)
   - This code node performs automated tasks as part of the workflow.
18. **Baserow Upload File** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
19. **Baserow Update Row** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
20. **Group By FieldName** (`code`)
   - This code node performs automated tasks as part of the workflow.
21. **Update Airtable Row** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
22. **Prep Data for Insert1** (`code`)
   - This code node performs automated tasks as part of the workflow.
23. **Prep Data for Insert** (`code`)
   - This code node performs automated tasks as part of the workflow.
24. **Airtable Create Record** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: create
25. **Show Completion!** (`form`)
   - This form node performs automated tasks as part of the workflow.
   - 操作: completion
26. **Show Completion!1** (`form`)
   - This form node performs automated tasks as part of the workflow.
   - 操作: completion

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

- **创建时间**: 2025-09-29T07:07:53.007168
- **更新时间**: 2025-09-29T07:07:53.007224
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
